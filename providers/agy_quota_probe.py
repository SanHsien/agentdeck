# SPDX-License-Identifier: AGPL-3.0-only
# Copyright (C) 2026 lollapalooza <https://github.com/aqua5230>
#
# Part of "usage". Free software licensed under the GNU Affero General Public
# License v3.0 only; see the LICENSE file for full terms and the warranty disclaimer.

"""Read Antigravity quota through the official ``agy`` CLI.

Runs ``agy usage --json`` (``agy -p /usage --output-format json`` on builds older
than 1.5.22) and parses the ``command.data`` groups it prints. Neither command calls
a model, and this module never reads, refreshes or forwards the CLI's OAuth token:
the CLI authenticates itself, we only read its stdout.
"""

from __future__ import annotations

import json
import os
import re
import shutil
import subprocess
import tempfile
import time
from contextlib import suppress
from dataclasses import dataclass
from datetime import UTC, datetime, timedelta
from email.utils import parsedate_to_datetime
from pathlib import Path

from subprocess_utils import creation_flags

CACHE_PATH = Path(os.path.expanduser("~/.agentdeck/agy_quota_cache.json"))
# ``agy usage`` landed in agy 1.5.22. An older build would take ``usage`` as a prompt
# and call the model, so the subcommand is used only after ``agy --version`` confirms it.
_USAGE_SUBCOMMAND_MIN_VERSION = (1, 5, 22)
_usage_subcommand_support: dict[tuple[str, int], bool] = {}
_AUX_COMMAND_TIMEOUT_SECONDS = 5.0
# The CLI prints a small JSON document; cap the read so a broken run cannot make us
# buffer an unbounded response.
_MAX_RESPONSE_BYTES = 4 * 1024 * 1024
_RATE_LIMIT_PATTERN = re.compile(
    r"\b429\b|rate.?limit|too many requests|resource.?exhausted", re.IGNORECASE
)

_DEFAULT_RETRY_AFTER_SECONDS = 60.0
_MAX_RETRY_AFTER_SECONDS = 3600.0
_rate_limit_until_monotonic = 0.0


@dataclass(frozen=True, slots=True)
class AgyQuotaWindow:
    """Remaining quota and its reported reset countdown."""

    remaining_percent: float
    resets_in: str | None
    resets_in_minutes: int | None


@dataclass(frozen=True, slots=True)
class AgyQuotaGroup:
    """Quota windows shared by a named group of Antigravity models."""

    name: str
    models: list[str]
    weekly: AgyQuotaWindow
    five_hour: AgyQuotaWindow


@dataclass(frozen=True, slots=True)
class AgyQuotaResult:
    """All model groups returned by one quota probe."""

    groups: list[AgyQuotaGroup]
    fetched_at: str


def probe_quota(timeout_seconds: float = 15) -> AgyQuotaResult | None:
    """Fetch the quota summary from the official CLI, returning no result on failure."""
    if timeout_seconds <= 0:
        return None
    agy = find_agy()
    if agy is None:
        return None
    deadline = time.monotonic() + timeout_seconds
    if cli_login_status(agy, min(_AUX_COMMAND_TIMEOUT_SECONDS, timeout_seconds)) is False:
        # Signed out: ``agy usage`` could open a browser sign-in page, so do not run it.
        return None
    subcommand = _supports_usage_subcommand(agy, min(_AUX_COMMAND_TIMEOUT_SECONDS, timeout_seconds))
    remaining = deadline - time.monotonic()
    if remaining <= 0:
        return None
    raw = _run_usage_command(agy, remaining, subcommand)
    if raw is None:
        return None
    groups_raw = _extract_groups(raw)
    if not groups_raw:
        return None
    return _build_result(groups_raw)


def find_agy() -> str | None:
    """Find the Antigravity CLI in PATH or common user installation paths."""
    path = shutil.which("agy")
    if path is not None:
        return path
    for candidate in (
        "~/.local/bin/agy",
        "~/AppData/Local/agy/bin/agy.exe",
        "/opt/homebrew/bin/agy",
        "/usr/local/bin/agy",
    ):
        expanded = os.path.expanduser(candidate)
        if os.path.isfile(expanded) and os.access(expanded, os.X_OK):
            return expanded
    return None


def load_quota(max_age_minutes: float = 5) -> AgyQuotaResult | None:
    """Return fresh cached quota, otherwise probe and preserve stale fallback."""
    cached = _read_cache()
    if cached is not None and _is_fresh(cached, max_age_minutes):
        return cached
    if time.monotonic() < _rate_limit_until_monotonic:
        return cached

    probed = probe_quota()
    if probed is None:
        return cached
    _write_cache(probed)
    return probed


def cli_login_status(agy: str, timeout: float) -> bool | None:
    """Return whether ``agy login --status`` reports a session, or None when unknown."""
    try:
        completed = subprocess.run(  # noqa: S603 - resolved local Antigravity CLI
            [agy, "login", "--status"],
            check=False,
            capture_output=True,
            encoding="utf-8",
            errors="replace",
            timeout=timeout,
            stdin=subprocess.DEVNULL,
            creationflags=creation_flags(),
        )
    except (OSError, subprocess.SubprocessError):
        return None
    if completed.returncode == 0:
        return True
    output = f"{completed.stdout or ''}\n{completed.stderr or ''}".lower()
    if completed.returncode == 1 and "not signed in" in output:
        return False
    return None


def _supports_usage_subcommand(agy: str, timeout: float) -> bool:
    """Whether this agy build has the ``usage`` subcommand, cached per executable."""
    try:
        key = (agy, os.stat(agy).st_mtime_ns)
    except OSError:
        return False
    cached = _usage_subcommand_support.get(key)
    if cached is not None:
        return cached
    try:
        completed = subprocess.run(  # noqa: S603 - resolved local Antigravity CLI
            [agy, "--version"],
            check=False,
            capture_output=True,
            encoding="utf-8",
            errors="replace",
            timeout=timeout,
            stdin=subprocess.DEVNULL,
            creationflags=creation_flags(),
        )
    except (OSError, subprocess.SubprocessError):
        return False
    if completed.returncode != 0:
        return False
    match = re.search(r"(\d+)\.(\d+)\.(\d+)", completed.stdout or "")
    if match is None:
        return False
    supported = tuple(int(part) for part in match.groups()) >= _USAGE_SUBCOMMAND_MIN_VERSION
    _usage_subcommand_support[key] = supported
    return supported


def _run_usage_command(agy: str, timeout: float, subcommand: bool) -> object:
    """Run the usage command and return ``command.data`` from its JSON, or None."""
    log_path = CACHE_PATH.parent / "agy_usage_cli.log"
    with suppress(OSError):
        log_path.parent.mkdir(parents=True, exist_ok=True)
    # --log-file is a global flag: it must come before the subcommand. Reusing one file
    # keeps every probe from leaving a new log in the CLI's own log directory.
    command = (
        [agy, "--log-file", str(log_path), "usage", "--json"]
        if subcommand
        else [agy, "-p", "/usage", "--output-format", "json", "--log-file", str(log_path)]
    )
    try:
        completed = subprocess.run(  # noqa: S603 - resolved local Antigravity CLI
            command,
            check=False,
            capture_output=True,
            encoding="utf-8",
            errors="replace",
            timeout=timeout,
            stdin=subprocess.DEVNULL,
            creationflags=creation_flags(),
        )
    except (OSError, subprocess.SubprocessError):
        return None
    stdout = completed.stdout or ""
    if completed.returncode != 0:
        if _RATE_LIMIT_PATTERN.search(f"{stdout}\n{completed.stderr or ''}"):
            _set_rate_limit_backoff(None)
        return None
    if len(stdout.encode("utf-8")) > _MAX_RESPONSE_BYTES:
        return None
    try:
        payload = json.loads(stdout)
    except ValueError:
        return None
    if not isinstance(payload, dict):
        return None
    command_info = payload.get("command")
    return command_info.get("data") if isinstance(command_info, dict) else None


def _set_rate_limit_backoff(retry_after: str | None) -> None:
    global _rate_limit_until_monotonic

    deadline = time.monotonic() + _parse_retry_after(retry_after)
    _rate_limit_until_monotonic = max(_rate_limit_until_monotonic, deadline)


def _parse_retry_after(retry_after: str | None) -> float:
    """Convert Retry-After seconds or an HTTP-date to a bounded delay."""
    delay = _DEFAULT_RETRY_AFTER_SECONDS
    if isinstance(retry_after, str):
        value = retry_after.strip()
        if value.isdigit():
            with suppress(ValueError, OverflowError):
                delay = float(value)
        elif value:
            try:
                retry_at = parsedate_to_datetime(value)
                if retry_at.tzinfo is None:
                    retry_at = retry_at.replace(tzinfo=UTC)
                delay = (retry_at.astimezone(UTC) - datetime.now(UTC)).total_seconds()
            except (TypeError, ValueError, OverflowError):
                pass
    return max(0.0, min(delay, _MAX_RETRY_AFTER_SECONDS))


def _extract_groups(raw: object) -> list[dict[str, object]] | None:
    """Pull the groups array from any of its three known nesting locations."""
    if not isinstance(raw, dict):
        return None
    direct = raw.get("groups")
    if isinstance(direct, list):
        return [group for group in direct if isinstance(group, dict)]
    for wrapper_key in ("response", "summary"):
        wrapper = raw.get(wrapper_key)
        if isinstance(wrapper, dict):
            inner = wrapper.get("groups")
            if isinstance(inner, list):
                return [group for group in inner if isinstance(group, dict)]
    return None


def _build_result(groups_raw: list[dict[str, object]]) -> AgyQuotaResult | None:
    """Classify buckets into the Gemini / Claude-GPT groups UI expects."""
    windows: dict[str, dict[str, AgyQuotaWindow]] = {}
    for group in groups_raw:
        group_id = _group_id(group)
        if group_id is None:
            continue
        buckets = group.get("buckets")
        if not isinstance(buckets, list):
            continue
        slot = windows.setdefault(group_id, {})
        for bucket in buckets:
            if not isinstance(bucket, dict) or _bucket_disabled(bucket):
                continue
            period = _bucket_period(bucket)
            if period is None or period in slot:
                continue
            window = _bucket_to_window(bucket)
            if window is None:
                continue
            slot[period] = window
    result_groups = _assemble_groups(windows)
    if not result_groups:
        return None
    return AgyQuotaResult(groups=result_groups, fetched_at=datetime.now(UTC).isoformat())


def _assemble_groups(
    windows: dict[str, dict[str, AgyQuotaWindow]],
) -> list[AgyQuotaGroup]:
    """Lay out the two UI groups in fixed order, filling missing windows as full."""
    full = AgyQuotaWindow(100.0, None, None)
    layout = (
        ("gemini", "GEMINI MODELS", ["Gemini Flash", "Gemini Pro"]),
        ("claude-gpt", "CLAUDE AND GPT MODELS", ["Claude Opus", "Claude Sonnet", "GPT-OSS"]),
    )
    groups: list[AgyQuotaGroup] = []
    for group_id, name, models in layout:
        slot = windows.get(group_id)
        if slot is None:
            continue
        groups.append(
            AgyQuotaGroup(
                name=name,
                models=list(models),
                weekly=slot.get("weekly", full),
                five_hour=slot.get("session", full),
            )
        )
    return groups


def _group_id(group: dict[str, object]) -> str | None:
    name = _coerce_str(group.get("displayName")) or _coerce_str(group.get("name"))
    if name is None:
        return None
    lower = name.lower()
    if "gemini" in lower:
        return "gemini"
    if "claude" in lower or "gpt" in lower:
        return "claude-gpt"
    return None


def _bucket_period(bucket: dict[str, object]) -> str | None:
    label = " ".join(
        [
            _coerce_str(bucket.get("bucketId")) or "",
            _coerce_str(bucket.get("id")) or "",
            _coerce_str(bucket.get("displayName")) or "",
            _coerce_str(bucket.get("name")) or "",
            _coerce_str(bucket.get("window")) or "",
        ]
    ).lower()
    if "week" in label or "7d" in label or "seven" in label:
        return "weekly"
    if "session" in label or "5" in label or "hour" in label:
        return "session"
    return None


def _bucket_disabled(bucket: dict[str, object]) -> bool:
    value = bucket.get("disabled")
    if isinstance(value, bool):
        return value
    if isinstance(value, (int, float)) and not isinstance(value, bool):
        return value != 0
    text = _coerce_str(value)
    return text is not None and text.lower() in {"true", "1"}


def _bucket_to_window(bucket: dict[str, object]) -> AgyQuotaWindow | None:
    fraction = _remaining_fraction(bucket)
    if fraction is None:
        return None
    remaining = max(0.0, min(1.0, fraction)) * 100.0
    reset_time = _bucket_reset_time(bucket)
    if remaining >= 100.0 and reset_time is None:
        return AgyQuotaWindow(100.0, None, None)
    if reset_time is None:
        return AgyQuotaWindow(remaining, None, None)
    minutes = _minutes_until(reset_time)
    if minutes is None:
        return AgyQuotaWindow(remaining, None, None)
    minutes = max(0, minutes)
    return AgyQuotaWindow(remaining, _format_resets_in(minutes), minutes)


def _remaining_fraction(bucket: dict[str, object]) -> float | None:
    """Read remainingFraction across its three shapes (flat, nested, or case-tagged)."""
    for key in ("remainingFraction", "remaining_fraction"):
        value = _coerce_float(bucket.get(key))
        if value is not None:
            return value
    remaining = bucket.get("remaining")
    if not isinstance(remaining, dict):
        return None
    for key in ("remainingFraction", "remaining_fraction"):
        value = _coerce_float(remaining.get(key))
        if value is not None:
            return value
    if _coerce_str(remaining.get("case")) == "remainingFraction":
        return _coerce_float(remaining.get("value"))
    return None


def _bucket_reset_time(bucket: dict[str, object]) -> str | None:
    for key in ("resetTime", "reset_time", "resetAt", "reset_at"):
        value = _coerce_str(bucket.get(key))
        if value:
            return value
    return None



def _minutes_until(reset_time: str) -> int | None:
    parsed = _parse_timestamp(reset_time)
    if parsed is None:
        return None
    delta_seconds = (parsed - datetime.now(UTC)).total_seconds()
    return int(delta_seconds // 60)


def _format_resets_in(minutes: int) -> str:
    if minutes >= 60:
        return f"{minutes // 60}h {minutes % 60}m"
    return f"{minutes}m"


def _coerce_str(value: object) -> str | None:
    if isinstance(value, bool):
        return None
    if isinstance(value, str):
        text = value.strip()
        return text or None
    if isinstance(value, (int, float)):
        return str(value)
    return None


def _coerce_float(value: object) -> float | None:
    if isinstance(value, bool):
        return None
    if isinstance(value, (int, float)):
        return float(value)
    if isinstance(value, str):
        try:
            return float(value.strip())
        except ValueError:
            return None
    return None


def _is_fresh(result: AgyQuotaResult, max_age_minutes: float) -> bool:
    if max_age_minutes < 0:
        return False
    fetched_at = _parse_timestamp(result.fetched_at)
    if fetched_at is None:
        return False
    return datetime.now(UTC) - fetched_at <= timedelta(minutes=max_age_minutes)


def _parse_timestamp(value: str) -> datetime | None:
    try:
        timestamp = datetime.fromisoformat(value.replace("Z", "+00:00"))
    except ValueError:
        return None
    if timestamp.tzinfo is None:
        return None
    return timestamp.astimezone(UTC)


def _read_cache() -> AgyQuotaResult | None:
    try:
        with CACHE_PATH.open(encoding="utf-8") as cache_file:
            payload: object = json.load(cache_file)
    except (OSError, UnicodeDecodeError, json.JSONDecodeError):
        return None
    return _result_from_payload(payload)


def _write_cache(result: AgyQuotaResult) -> None:
    temporary_path: str | None = None
    try:
        CACHE_PATH.parent.mkdir(parents=True, exist_ok=True)
        fd, temporary_path = tempfile.mkstemp(dir=CACHE_PATH.parent, suffix=".tmp")
        with os.fdopen(fd, "w", encoding="utf-8") as cache_file:
            json.dump(_result_to_payload(result), cache_file, ensure_ascii=False)
        os.replace(temporary_path, CACHE_PATH)
        temporary_path = None
    except OSError:
        return
    finally:
        if temporary_path is not None:
            with suppress(OSError):
                os.unlink(temporary_path)


def _result_to_payload(result: AgyQuotaResult) -> dict[str, object]:
    return {
        "fetched_at": result.fetched_at,
        "groups": [
            {
                "name": group.name,
                "models": group.models,
                "weekly": _window_to_payload(group.weekly),
                "five_hour": _window_to_payload(group.five_hour),
            }
            for group in result.groups
        ],
    }


def _window_to_payload(window: AgyQuotaWindow) -> dict[str, float | int | str | None]:
    return {
        "remaining_percent": window.remaining_percent,
        "resets_in": window.resets_in,
        "resets_in_minutes": window.resets_in_minutes,
    }


def _result_from_payload(payload: object) -> AgyQuotaResult | None:
    if not isinstance(payload, dict):
        return None
    fetched_at = payload.get("fetched_at")
    raw_groups = payload.get("groups")
    if not isinstance(fetched_at, str) or _parse_timestamp(fetched_at) is None:
        return None
    if not isinstance(raw_groups, list) or not raw_groups:
        return None
    groups: list[AgyQuotaGroup] = []
    for raw_group in raw_groups:
        group = _group_from_payload(raw_group)
        if group is None:
            return None
        groups.append(group)
    return AgyQuotaResult(groups=groups, fetched_at=fetched_at)


def _group_from_payload(payload: object) -> AgyQuotaGroup | None:
    if not isinstance(payload, dict):
        return None
    name = payload.get("name")
    models = payload.get("models")
    weekly = _window_from_payload(payload.get("weekly"))
    five_hour = _window_from_payload(payload.get("five_hour"))
    if (
        not isinstance(name, str)
        or not name
        or not isinstance(models, list)
        or not all(isinstance(model, str) and model for model in models)
        or weekly is None
        or five_hour is None
    ):
        return None
    return AgyQuotaGroup(name=name, models=models, weekly=weekly, five_hour=five_hour)


def _window_from_payload(payload: object) -> AgyQuotaWindow | None:
    if not isinstance(payload, dict):
        return None
    remaining_percent = payload.get("remaining_percent")
    resets_in = payload.get("resets_in")
    resets_in_minutes = payload.get("resets_in_minutes")
    if (
        not isinstance(remaining_percent, (int, float))
        or isinstance(remaining_percent, bool)
        or not 0 <= float(remaining_percent) <= 100
        or (resets_in is not None and not isinstance(resets_in, str))
        or (resets_in_minutes is not None and not isinstance(resets_in_minutes, int))
    ):
        return None
    if (resets_in is None) != (resets_in_minutes is None):
        return None
    return AgyQuotaWindow(
        remaining_percent=float(remaining_percent),
        resets_in=resets_in,
        resets_in_minutes=resets_in_minutes,
    )

