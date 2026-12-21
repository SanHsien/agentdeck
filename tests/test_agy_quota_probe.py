# SPDX-License-Identifier: AGPL-3.0-only
# Copyright (C) 2026 lollapalooza <https://github.com/aqua5230>

from __future__ import annotations

import json
import os
import shutil
import subprocess
from collections.abc import Iterator
from datetime import UTC, datetime, timedelta
from email.utils import format_datetime
from pathlib import Path

import pytest

from providers import agy_quota_probe
from providers.agy_quota_probe import (
    AgyQuotaGroup,
    AgyQuotaResult,
    AgyQuotaWindow,
)
from providers.agy_quota_probe import (
    find_agy as find_agy,
)

# A reset time comfortably in the future so minute rounding never flips the sign
# during a test run; we only assert structure, not the exact countdown.
_FUTURE_RESET = (datetime.now(UTC) + timedelta(days=7)).isoformat()


_FAKE_AGY: list[str] = []


@pytest.fixture(autouse=True)
def _reset_backoff(monkeypatch: pytest.MonkeyPatch, tmp_path: Path) -> Iterator[None]:
    """Isolate the cache and give the probe a real (empty) file to stand in for agy."""
    fake_agy = tmp_path / "agy.exe"
    fake_agy.touch()
    _FAKE_AGY[:] = [str(fake_agy)]
    monkeypatch.setattr(agy_quota_probe, "CACHE_PATH", tmp_path / "agy_quota_cache.json")
    agy_quota_probe._rate_limit_until_monotonic = 0.0
    agy_quota_probe._usage_subcommand_support.clear()
    yield
    agy_quota_probe._rate_limit_until_monotonic = 0.0
    agy_quota_probe._usage_subcommand_support.clear()


@pytest.mark.parametrize(
    ("value", "expected"),
    [("120", 120.0), (None, 60.0), ("not-a-date", 60.0), ("999999", 3600.0)],
)
def test_retry_after_is_parsed_and_bounded(value: str | None, expected: float) -> None:
    assert agy_quota_probe._parse_retry_after(value) == expected


def test_retry_after_accepts_http_date() -> None:
    retry_at = datetime.now(UTC) + timedelta(seconds=120)
    assert agy_quota_probe._parse_retry_after(format_datetime(retry_at)) == pytest.approx(
        120.0, abs=2.0
    )


def test_rate_limit_sets_backoff(monkeypatch: pytest.MonkeyPatch) -> None:
    monkeypatch.setattr("providers.agy_quota_probe.time.monotonic", lambda: 1000.0)

    agy_quota_probe._set_rate_limit_backoff("90")

    assert agy_quota_probe._rate_limit_until_monotonic == 1090.0


def test_shorter_retry_after_does_not_shorten_existing_backoff(
    monkeypatch: pytest.MonkeyPatch,
) -> None:
    monkeypatch.setattr("providers.agy_quota_probe.time.monotonic", lambda: 1000.0)
    agy_quota_probe._rate_limit_until_monotonic = 4600.0

    agy_quota_probe._set_rate_limit_backoff("60")

    assert agy_quota_probe._rate_limit_until_monotonic == 4600.0


# --- find_agy (unchanged behavior) -----------------------------------------


def test_find_agy_returns_path_from_which(monkeypatch: pytest.MonkeyPatch) -> None:
    monkeypatch.setattr(shutil, "which", lambda _: "/custom/bin/agy")

    assert agy_quota_probe.find_agy() == "/custom/bin/agy"


def test_find_agy_falls_back_to_user_path(
    monkeypatch: pytest.MonkeyPatch,
    tmp_path: Path,
) -> None:
    agy_path = tmp_path / ".local" / "bin" / "agy"
    agy_path.parent.mkdir(parents=True)
    agy_path.touch()
    agy_path.chmod(0o755)
    monkeypatch.setattr(shutil, "which", lambda _: None)
    monkeypatch.setattr(
        os.path,
        "expanduser",
        lambda path: str(tmp_path / path.removeprefix("~/")),
    )

    assert agy_quota_probe.find_agy() == str(agy_path)


def test_find_agy_returns_none_when_all_paths_miss(
    monkeypatch: pytest.MonkeyPatch,
    tmp_path: Path,
) -> None:
    monkeypatch.setattr(shutil, "which", lambda _: None)
    monkeypatch.setattr(
        os.path,
        "expanduser",
        lambda path: str(tmp_path / path.removeprefix("~/")),
    )

    assert agy_quota_probe.find_agy() is None


# --- response parsing ------------------------------------------------------


def _groups_payload(groups: list[dict[str, object]], *, wrap: str | None = None) -> object:
    body: dict[str, object] = {"groups": groups}
    if wrap is None:
        return body
    return {wrap: body}


def _bucket(
    *,
    bucket_id: str = "weekly",
    name: str | None = None,
    window: str = "WEEK",
    remaining: object,
    reset_time: str | None = _FUTURE_RESET,
    disabled: bool | None = None,
) -> dict[str, object]:
    if name is None:
        name = "Five Hour Limit" if bucket_id == "session" else "Weekly Limit"
    bucket: dict[str, object] = {
        "bucketId": bucket_id,
        "displayName": name,
        "window": window,
    }
    bucket.update(remaining if isinstance(remaining, dict) else {"remainingFraction": remaining})
    if reset_time is not None:
        bucket["resetTime"] = reset_time
    if disabled is not None:
        bucket["disabled"] = disabled
    return bucket


def _gemini_group(buckets: list[dict[str, object]]) -> dict[str, object]:
    return {"displayName": "Gemini Models", "buckets": buckets}


def test_extract_groups_finds_direct_response_summary_and_nested() -> None:
    group = _gemini_group([_bucket(remaining=0.83, bucket_id="weekly")])

    direct = agy_quota_probe._extract_groups(_groups_payload([group]))
    assert direct is not None and len(direct) == 1

    wrapped = agy_quota_probe._extract_groups(_groups_payload([group], wrap="response"))
    assert wrapped is not None and len(wrapped) == 1

    summary = agy_quota_probe._extract_groups(_groups_payload([group], wrap="summary"))
    assert summary is not None and len(summary) == 1


def test_build_result_parses_group_and_windows() -> None:
    groups_raw = [
        _gemini_group(
            [
                _bucket(remaining=0.8328, bucket_id="weekly", name="Weekly Limit"),
                _bucket(remaining=0.9527, bucket_id="session", name="Five Hour", window="5h"),
            ]
        )
    ]

    result = agy_quota_probe._build_result(groups_raw)

    assert result is not None
    assert [group.name for group in result.groups] == ["GEMINI MODELS"]
    gemini = result.groups[0]
    assert gemini.models == ["Gemini Flash", "Gemini Pro"]
    assert gemini.weekly.remaining_percent == pytest.approx(83.28)
    assert gemini.weekly.resets_in_minutes is not None and gemini.weekly.resets_in_minutes > 0
    assert gemini.weekly.resets_in is not None and "h" in gemini.weekly.resets_in
    assert gemini.five_hour.remaining_percent == pytest.approx(95.27)
    assert gemini.five_hour.resets_in is not None


def test_build_result_handles_remaining_fraction_three_shapes() -> None:
    for remaining in (
        {"remainingFraction": 0.5},
        {"remaining": {"remainingFraction": 0.5}},
        {"remaining": {"case": "remainingFraction", "value": 0.5}},
    ):
        groups_raw = [_gemini_group([_bucket(remaining=remaining, bucket_id="weekly")])]
        result = agy_quota_probe._build_result(groups_raw)
        assert result is not None
        assert result.groups[0].weekly.remaining_percent == pytest.approx(50.0)


def test_build_result_full_bucket_without_reset_time_is_full_window() -> None:
    groups_raw = [
        _gemini_group(
            [_bucket(remaining=1.0, bucket_id="weekly", reset_time=None)]
        )
    ]

    result = agy_quota_probe._build_result(groups_raw)

    assert result is not None
    assert result.groups[0].weekly == AgyQuotaWindow(100.0, None, None)


def test_build_result_non_full_bucket_without_reset_time_has_no_countdown() -> None:
    groups_raw = [
        _gemini_group([_bucket(remaining=0.4, bucket_id="weekly", reset_time=None)])
    ]

    result = agy_quota_probe._build_result(groups_raw)

    assert result is not None
    window = result.groups[0].weekly
    assert window.remaining_percent == pytest.approx(40.0)
    assert window.resets_in is None
    assert window.resets_in_minutes is None


def test_build_result_skips_disabled_bucket_and_fills_missing_window_as_full() -> None:
    groups_raw = [
        _gemini_group(
            [
                _bucket(
                    remaining=0.1,
                    bucket_id="weekly",
                    disabled=True,
                ),
                _bucket(remaining=0.7, bucket_id="session", window="5h"),
            ]
        )
    ]

    result = agy_quota_probe._build_result(groups_raw)

    assert result is not None
    gemini = result.groups[0]
    # Disabled weekly dropped; only the session bucket survived.
    assert gemini.weekly == AgyQuotaWindow(100.0, None, None)
    assert gemini.five_hour.remaining_percent == pytest.approx(70.0)


def test_build_result_returns_none_when_no_known_group() -> None:
    groups_raw: list[dict[str, object]] = [{"displayName": "Unknown Tier", "buckets": []}]

    assert agy_quota_probe._build_result(groups_raw) is None


def test_build_result_splits_gemini_and_claude_gpt_groups() -> None:
    groups_raw: list[dict[str, object]] = [
        {"displayName": "Gemini Models", "buckets": [_bucket(remaining=0.9, bucket_id="weekly")]},
        {
            "displayName": "Claude and GPT Models",
            "buckets": [_bucket(remaining=0.2, bucket_id="session", window="5h")],
        },
    ]

    result = agy_quota_probe._build_result(groups_raw)

    assert result is not None
    assert [group.name for group in result.groups] == [
        "GEMINI MODELS",
        "CLAUDE AND GPT MODELS",
    ]
    assert result.groups[1].models == ["Claude Opus", "Claude Sonnet", "GPT-OSS"]


# --- probe_quota end-to-end (mocked agy subprocess) -------------------------

def _cli_bucket(
    bucket_id: str,
    window: str,
    remaining: float,
    reset_time: str | None,
    *,
    disabled: bool = False,
) -> dict[str, object]:
    bucket: dict[str, object] = {
        "id": bucket_id,
        "name": "Weekly Limit Remaining" if window == "weekly" else "Five Hour Limit Remaining",
        "description": "free text the probe ignores",
        "window": window,
    }
    if disabled:
        bucket["disabled"] = True
    bucket["remaining_fraction"] = remaining
    if reset_time is not None:
        bucket["reset_time"] = reset_time
    return bucket


def _usage_payload(*, disabled_claude: bool = True) -> dict[str, object]:
    """Same shape as the real ``agy usage --json`` stdout (agy 1.6.1)."""
    reset = (datetime.now(UTC) + timedelta(hours=1, minutes=40, seconds=30)).isoformat()
    weekly_reset = (datetime.now(UTC) + timedelta(days=5, hours=18)).isoformat()
    groups = [
        {
            "name": "Gemini Models",
            "description": "Models within this group: Gemini Neon, Gemini Carbon",
            "buckets": [
                _cli_bucket("gemini-weekly", "weekly", 0.5439007878303528, weekly_reset),
                _cli_bucket("gemini-5h", "5h", 0.750296950340271, reset),
            ],
        },
        {
            "name": "Claude and GPT models",
            "description": "Models within this group: Claude Opus 5.5, Claude Sonnet 5.5",
            "buckets": [
                _cli_bucket("3p-weekly", "weekly", 0, weekly_reset),
                _cli_bucket("3p-5h", "5h", 1, None, disabled=disabled_claude),
            ],
        },
    ]
    return {
        "conversation_id": "",
        "status": "SUCCESS",
        "response": "Gemini Models\tWeekly Limit Remaining\t54%\n",
        "usage": {"input_tokens": 0, "output_tokens": 0, "total_tokens": 0},
        "command": {"name": "usage", "data": {"description": "ignored", "groups": groups}},
    }


def _arm_cli(
    monkeypatch: pytest.MonkeyPatch,
    *,
    stdout: str | None = None,
    returncode: int = 0,
    stderr: str = "",
    version: str = "1.6.1",
    login_status: tuple[int, str] = (0, "Signed in as someone (Google OAuth)."),
    usage_error: BaseException | None = None,
) -> list[list[str]]:
    """Replace subprocess.run so no real agy, network or model is ever touched."""
    calls: list[list[str]] = []

    def fake_run(command: list[str], **kwargs: object) -> subprocess.CompletedProcess[str]:
        calls.append(command)
        assert kwargs["timeout"] is not None and float(str(kwargs["timeout"])) > 0
        assert "creationflags" in kwargs
        assert kwargs["stdin"] is subprocess.DEVNULL
        if command[1:] == ["--version"]:
            return subprocess.CompletedProcess(command, 0, version, "")
        if command[1:] == ["login", "--status"]:
            code, text = login_status
            return subprocess.CompletedProcess(command, code, text, "")
        if usage_error is not None:
            raise usage_error
        return subprocess.CompletedProcess(
            command, returncode, json.dumps(_usage_payload()) if stdout is None else stdout, stderr
        )

    monkeypatch.setattr(agy_quota_probe, "find_agy", lambda: _FAKE_AGY[0])
    monkeypatch.setattr(subprocess, "run", fake_run)
    return calls


def _usage_calls(calls: list[list[str]]) -> list[list[str]]:
    return [c for c in calls if "--version" not in c and "login" not in c]


def test_probe_quota_parses_official_cli_output(monkeypatch: pytest.MonkeyPatch) -> None:
    calls = _arm_cli(monkeypatch)

    result = agy_quota_probe.probe_quota()

    assert result is not None
    assert [group.name for group in result.groups] == ["GEMINI MODELS", "CLAUDE AND GPT MODELS"]
    gemini, claude = result.groups
    assert gemini.weekly.remaining_percent == pytest.approx(54.39007878303528)
    assert gemini.five_hour.remaining_percent == pytest.approx(75.0296950340271)
    assert gemini.five_hour.resets_in_minutes in (99, 100)
    assert gemini.five_hour.resets_in is not None
    assert gemini.weekly.resets_in_minutes is not None and gemini.weekly.resets_in_minutes > 7000
    assert claude.weekly.remaining_percent == 0.0
    # The disabled 3p-5h bucket is skipped, so that window is reported as full.
    assert claude.five_hour == AgyQuotaWindow(100.0, None, None)
    usage = _usage_calls(calls)
    assert len(usage) == 1
    assert usage[0][0] == _FAKE_AGY[0]
    assert usage[0][-2:] == ["usage", "--json"]


def test_probe_quota_matches_the_previous_api_shape(monkeypatch: pytest.MonkeyPatch) -> None:
    """Same data through the old camelCase API shape and the CLI shape gives one result."""
    _arm_cli(monkeypatch)
    from_cli = agy_quota_probe.probe_quota()
    payload = _usage_payload()
    command = payload["command"]
    assert isinstance(command, dict)
    cli_groups = command["data"]["groups"]
    api_groups = [
        {
            "displayName": group["name"],
            "buckets": [
                {
                    "bucketId": bucket["id"],
                    "displayName": bucket["name"],
                    "window": bucket["window"],
                    "remainingFraction": bucket["remaining_fraction"],
                    **({"resetTime": bucket["reset_time"]} if "reset_time" in bucket else {}),
                    **({"disabled": True} if bucket.get("disabled") else {}),
                }
                for bucket in group["buckets"]
            ],
        }
        for group in cli_groups
    ]
    groups_raw = agy_quota_probe._extract_groups({"groups": api_groups})
    assert groups_raw is not None
    from_api = agy_quota_probe._build_result(groups_raw)

    assert from_cli is not None and from_api is not None
    assert from_cli.groups == from_api.groups


def test_probe_quota_treats_every_disabled_bucket_as_full(
    monkeypatch: pytest.MonkeyPatch,
) -> None:
    payload = _usage_payload()
    command = payload["command"]
    assert isinstance(command, dict)
    for group in command["data"]["groups"]:
        for bucket in group["buckets"]:
            bucket["disabled"] = True
    _arm_cli(monkeypatch, stdout=json.dumps(payload))

    result = agy_quota_probe.probe_quota()

    assert result is not None
    assert all(
        group.weekly == AgyQuotaWindow(100.0, None, None)
        and group.five_hour == AgyQuotaWindow(100.0, None, None)
        for group in result.groups
    )


def test_probe_quota_falls_back_to_print_mode_on_old_cli(monkeypatch: pytest.MonkeyPatch) -> None:
    calls = _arm_cli(monkeypatch, version="1.5.9")

    result = agy_quota_probe.probe_quota()

    assert result is not None
    usage = _usage_calls(calls)
    assert len(usage) == 1
    assert usage[0][1:5] == ["-p", "/usage", "--output-format", "json"]
    assert "usage" not in usage[0][1:2]


def test_probe_quota_uses_print_mode_when_version_is_unreadable(
    monkeypatch: pytest.MonkeyPatch,
) -> None:
    calls = _arm_cli(monkeypatch, version="no version here")

    assert agy_quota_probe.probe_quota() is not None
    assert "-p" in _usage_calls(calls)[0]


def test_probe_quota_returns_none_when_agy_is_missing(monkeypatch: pytest.MonkeyPatch) -> None:
    calls = _arm_cli(monkeypatch)
    monkeypatch.setattr(agy_quota_probe, "find_agy", lambda: None)

    assert agy_quota_probe.probe_quota() is None
    assert calls == []


def test_probe_quota_rejects_non_positive_timeout(monkeypatch: pytest.MonkeyPatch) -> None:
    calls = _arm_cli(monkeypatch)

    assert agy_quota_probe.probe_quota(0) is None
    assert calls == []


def test_probe_quota_does_not_run_usage_when_signed_out(monkeypatch: pytest.MonkeyPatch) -> None:
    calls = _arm_cli(monkeypatch, login_status=(1, "Not signed in."))

    assert agy_quota_probe.probe_quota() is None
    assert _usage_calls(calls) == []


def test_probe_quota_returns_none_on_non_zero_exit(monkeypatch: pytest.MonkeyPatch) -> None:
    _arm_cli(monkeypatch, returncode=1, stderr="Authentication required")

    assert agy_quota_probe.probe_quota() is None
    assert agy_quota_probe._rate_limit_until_monotonic == 0.0


def test_probe_quota_non_zero_exit_with_rate_limit_text_starts_backoff(
    monkeypatch: pytest.MonkeyPatch,
) -> None:
    monkeypatch.setattr("providers.agy_quota_probe.time.monotonic", lambda: 1000.0)
    _arm_cli(monkeypatch, returncode=1, stderr="HTTP 429: RESOURCE_EXHAUSTED")

    assert agy_quota_probe.probe_quota() is None
    assert agy_quota_probe._rate_limit_until_monotonic == 1060.0


@pytest.mark.parametrize("stdout", ["", "not json", "{broken", "[]", '"text"'])
def test_probe_quota_returns_none_on_malformed_json(
    monkeypatch: pytest.MonkeyPatch, stdout: str
) -> None:
    _arm_cli(monkeypatch, stdout=stdout)

    assert agy_quota_probe.probe_quota() is None


@pytest.mark.parametrize(
    "payload",
    [
        {"status": "SUCCESS", "response": "text only"},
        {"command": {"name": "usage"}},
        {"command": {"name": "usage", "data": {"groups": []}}},
        {"command": {"name": "usage", "data": {"groups": [{"name": "Other", "buckets": []}]}}},
    ],
)
def test_probe_quota_returns_none_when_output_has_no_known_groups(
    monkeypatch: pytest.MonkeyPatch, payload: dict[str, object]
) -> None:
    _arm_cli(monkeypatch, stdout=json.dumps(payload))

    assert agy_quota_probe.probe_quota() is None


def test_probe_quota_rejects_oversized_output(monkeypatch: pytest.MonkeyPatch) -> None:
    monkeypatch.setattr(agy_quota_probe, "_MAX_RESPONSE_BYTES", 64)
    _arm_cli(monkeypatch)

    assert agy_quota_probe.probe_quota() is None


def test_probe_quota_returns_none_on_timeout(monkeypatch: pytest.MonkeyPatch) -> None:
    _arm_cli(monkeypatch, usage_error=subprocess.TimeoutExpired(["agy"], 1))

    assert agy_quota_probe.probe_quota() is None


def test_probe_quota_returns_none_when_agy_cannot_launch(monkeypatch: pytest.MonkeyPatch) -> None:
    _arm_cli(monkeypatch, usage_error=OSError("cannot start"))

    assert agy_quota_probe.probe_quota() is None


def test_probe_quota_never_touches_credentials_or_network(
    monkeypatch: pytest.MonkeyPatch,
) -> None:
    _arm_cli(monkeypatch)
    for name in (
        "_resolve_access_token",
        "_read_token_file",
        "_read_windows_credential",
        "_read_macos_credential",
        "_post_json",
        "_refresh_token",
        "urlopen",
        "_CLIENT_ID",
        "_CLIENT_SECRET",
        "_USER_AGENT",
    ):
        assert not hasattr(agy_quota_probe, name), name

    assert agy_quota_probe.probe_quota() is not None


# --- load_quota + cache ----------------------------------------------------


def test_non_utf8_cache_still_allows_a_fresh_probe(
    monkeypatch: pytest.MonkeyPatch, tmp_path: Path,
) -> None:
    cache = tmp_path / "quota.json"
    cache.write_bytes(b"\xff\xfeinvalid")
    fresh = _result(datetime.now(UTC))
    monkeypatch.setattr(agy_quota_probe, "CACHE_PATH", cache)
    monkeypatch.setattr(agy_quota_probe, "probe_quota", lambda: fresh)
    assert agy_quota_probe.load_quota() == fresh
    assert agy_quota_probe._read_cache() == fresh


def test_load_quota_returns_fresh_cache_without_probing(
    monkeypatch: pytest.MonkeyPatch,
    tmp_path: Path,
) -> None:
    cache_path = tmp_path / "agy_quota_cache.json"
    cached = _result(datetime.now(UTC))
    monkeypatch.setattr(agy_quota_probe, "CACHE_PATH", cache_path)
    agy_quota_probe._write_cache(cached)
    monkeypatch.setattr(agy_quota_probe, "probe_quota", _unexpected_probe)

    assert agy_quota_probe.load_quota() == cached


def test_load_quota_probes_when_cache_is_stale(
    monkeypatch: pytest.MonkeyPatch,
    tmp_path: Path,
) -> None:
    cache_path = tmp_path / "agy_quota_cache.json"
    stale = _result(datetime.now(UTC) - timedelta(minutes=16))
    fresh = _result(datetime.now(UTC))
    monkeypatch.setattr(agy_quota_probe, "CACHE_PATH", cache_path)
    agy_quota_probe._write_cache(stale)
    monkeypatch.setattr(agy_quota_probe, "probe_quota", lambda: fresh)

    assert agy_quota_probe.load_quota(max_age_minutes=15) == fresh
    assert agy_quota_probe._read_cache() == fresh


def test_load_quota_returns_stale_cache_when_probe_fails(
    monkeypatch: pytest.MonkeyPatch,
    tmp_path: Path,
) -> None:
    cache_path = tmp_path / "agy_quota_cache.json"
    stale = _result(datetime.now(UTC) - timedelta(minutes=16))
    monkeypatch.setattr(agy_quota_probe, "CACHE_PATH", cache_path)
    agy_quota_probe._write_cache(stale)
    monkeypatch.setattr(agy_quota_probe, "probe_quota", lambda: None)

    assert agy_quota_probe.load_quota(max_age_minutes=15) == stale


def test_load_quota_returns_stale_cache_without_probe_during_backoff(
    monkeypatch: pytest.MonkeyPatch,
    tmp_path: Path,
) -> None:
    cache_path = tmp_path / "agy_quota_cache.json"
    stale = _result(datetime.now(UTC) - timedelta(minutes=16))
    monkeypatch.setattr(agy_quota_probe, "CACHE_PATH", cache_path)
    agy_quota_probe._write_cache(stale)
    monkeypatch.setattr("providers.agy_quota_probe.time.monotonic", lambda: 1000.0)
    agy_quota_probe._rate_limit_until_monotonic = 1090.0
    monkeypatch.setattr(agy_quota_probe, "probe_quota", _unexpected_probe)

    assert agy_quota_probe.load_quota(max_age_minutes=15) == stale


def _result(fetched_at: datetime) -> AgyQuotaResult:
    window = AgyQuotaWindow(83.28, "2h 5m", 125)
    group = AgyQuotaGroup("TEST MODELS", ["Test One"], window, window)
    return AgyQuotaResult([group], fetched_at.isoformat())


def _unexpected_probe() -> AgyQuotaResult | None:
    raise AssertionError("fresh cache must not call probe_quota")

