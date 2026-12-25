# Changelog

[繁體中文](CHANGELOG.md) · English

All notable changes to agentdeck are documented here.
Format follows [Keep a Changelog](https://keepachangelog.com/);
versions follow [Semantic Versioning 2.0.0](https://semver.org/).

## [Unreleased]

### Changed
- Unmaintained as of 2026-12-26: the project site is closed and the repository is archived. See the README for the reason and alternatives. The unreleased changes below exist only in the source.
- Antigravity quota now comes from the official CLI: agentdeck runs `agy usage --json` (falling back to `agy -p /usage --output-format json` before agy 1.5.22); neither calls a model. Per Antigravity terms section 6, agentdeck no longer reads, refreshes or forwards the Antigravity OAuth token, and the Credential Manager / token-file readers, the bundled OAuth client constants and the direct calls to Google's internal quota endpoint are gone; quota groups, percentages and reset times parse exactly as before. Diagnostics and the window keeper now only check that the `agy` executable exists, and after a keeper sign-in failure it retries only once `agy usage` succeeds. `SECURITY*.md` drops the matching endpoint and credential sections.

### Fixed
- **Claude Opus 5.6 and Sonnet 5.6 have an offline price and a short name.** Without a current downloaded price table, their usage was counted as $0.
- Antigravity window keeping waits for stored credentials to change after an authentication failure; only a digest is saved, signing in during a failed run does not block the new credential, and the five-hour dispatch cooldown remains. Reports recognize current model suffixes and gemini/ pricing keys, with Flash 3.8, Argon 4 and Hydrogen 4 short names; the status line localizes xhigh in both languages. Model enums no longer inflate input, thinking and response fields are corrected, missing response counts fall back to total output minus thinking, and old parse caches are rebuilt. Ported the keeper portions of upstream PRs #318/#319 and applicable fixes from #327/#328.
- Codex spawned subagents no longer lose all usage when their rollouts contain no replay of parent usage; replay exclusion and missing-parent safeguards remain, with parser and yearly caches refreshed. Antigravity status output separates quotas from model/context across two lines, adds local reset clocks and cross-day dates, and keeps narrow-terminal fallbacks. Offline pricing and report short names include Fable 5.2. Terse mode adds first-read clarity, structure words and plain wording in both languages; opening/reminder hooks move to 1.5/1.3. Ported applicable changes from upstream PRs #306–#310.
- Antigravity window keeping skips the CLI while offline without recording a dispatch. Reachability checks support HTTPS/all proxies and bound DNS plus TCP waits to three seconds. When Gemini is absent, another group's window cannot trigger a Gemini ping. Quota endpoint 401 responses clear the in-memory token cache, and non-UTF-8 cache files no longer block fresh probes. Partially ported from upstream PRs #297, #303 and #304.
- Codex update-age labels use muted text without warning symbols across all four themes, retaining their tooltips; Traditional Chinese identifies the update time and English uses min/hr. Antigravity, Grok and history-read errors retain warning styles. Classic softens cards and headings, adjusts quota-row spacing and range buttons, simplifies the daily total and improves dark-mode attribution readability; the Traditional Chinese session label reads "5 小時". Partially ported from upstream PR #295.
- Resume summaries exclude `!` shell commands and list commits and edits only after matching successful tool results (resume hook 1.11). External status lines no longer block repair of enabled session hooks; the status-line switch preserves external commands and backups, and Windows reports installation and launch-at-login failures. The tray offers 50/70/80/90/95% notification thresholds, preserves custom thresholds and notification state, keeps at least one threshold, and does not immediately warn for newly added thresholds below current usage. Ported applicable fixes from upstream PRs #289–#292.
- Antigravity usage refreshes when new generations exist only in SQLite WAL. Codex relative quota resets stay anchored to the event time; malformed status JSON falls back to the next source. Terminal reports use local times and calendar dates, render all-zero usage, and exclude cache reads from burn rate. Release tags must match the project version before querying GitHub; offline pricing includes gpt-6-astra-law. Hook self-repair preserves newer versions, including a newer forwarder during statusline updates. Ported applicable fixes from upstream PR #280 and #287.
- Keep disabled status lines disabled and restore a parked external status line during uninstall. Codex edits may change only the target key, reject fake headers inside multiline instructions, and verify written values; failed restores retain backups. CLI sorting falls back for fields absent from the data, and project daily usage uses each midnight's local offset to avoid missing usage across daylight-saving transitions. Partially ported from upstream `709ed56d`.
- Claude Code quota keeps updating when only one quota window is reported, instead of reverting to stale cached values. Expired windows remain for one cycle for 0% display and recovery notifications, then disappear. The opt-in window keeper remembers real reset times without arming on unknown reset times or plans that never reported a five-hour limit. Malformed windows still use fallback data and no longer crash reports. Ported from upstream PRs #274, #278 and #279; newer Claude Desktop samples still take precedence.

## [0.43.0] - 2026-11-08

### Added
- **Add `main.py --doctor --json` for issue diagnostics.** Reuses the status projection and adds environment, hook and local data-file checks under schema v1; paths and sensitive free text are masked by default, without starting a UI or repairing settings.
- **Add `main.py --status --json` CLI query emitting versioned health and quota JSON.** Schedulers and scripts can inspect Claude, Codex, and Antigravity quotas and health state with sensitive usernames, paths, and tokens redacted by default.

### Fixed
- **The offline price table gains gpt-6.1-sol and Haiku 5.5, Sonnet 5.5 cache reads drop to $0.10/Mtok, and Grok models resolve through their `xai/` price keys.** From upstream `45c5e55`, `de053b3`, `a74f6c1`, `c36d259`.
- **Project names decode for directories containing `-`, `.`, non-ASCII characters, emoji, or names cut at 200 characters.** From upstream `2229d95`, `fb46534`.
- **With several Claude Code windows open in one project, the resume hook no longer hands a new window a neighbour's live session.** Hook bumped to 1.9; installed copies update themselves. From upstream `121ac55`, `bef2f7b`.
- **The quota keeper's background ping no longer runs the user's hooks or shows up in `/resume`.** From upstream `5657c7e`, `ddf2ac0`.
- **The "Quit" label no longer renders as a missing-glyph box on the panel and tray menu.** From upstream PR #158.
- **The WebView2 profile lives in one folder, `~/.agentdeck/webview`.** From upstream `3ce97a2`.
- **The offline price table gains gpt-6.1-terra; panel titles no longer clip the descenders of g and y; the resume hook disables a repository's fsmonitor when running git status, so opening a malicious project cannot run its program (hook 1.10).** From upstream `b495eb3`, `75e1afe`, `cd1ce70`, `1c78dc4`.
- **Rewriting Codex `config.toml` now validates that the result still parses; spellings such as `features = { hooks = false }` or `features.hooks = false` leave the file untouched and log a warning instead of turning it into a config that cannot load.** From upstream `a8d5bd6`.
- **Project and model names in the report CSV that start with `=`, `+`, `-`, `@`, a tab or a carriage return get a leading single quote, so spreadsheets do not run them as formulas.** From the CSV part of upstream `83c56f4`.
- **The `usage export` CSV is now formula-injection safe too: string cells (agent_id, session_id, project, model, ...) starting with `=`, `+`, `-`, `@`, tab, or CR get a leading single quote; numeric cells are untouched, so negative numbers stay as they are.** Not fixed upstream; added here with the same rule as the report CSV.

## [0.42.2] - 2026-09-24

### Fixed
- **Uninstalling while the status-line switch is off now restores the pre-install status line.** The switch parked the live statusLine under the legacy `usage.previousStatusLine`, which uninstall never picked up, so the original setting was not restored. It now parks under `agentdeck.disabledStatusLine` (the old location is still read), and uninstall also restores Antigravity's status line. Ported from upstream `24f9ad8`.
- **Offline pricing now covers Opus 5.5, gpt-6-sol, and gpt-6-luna.** When the pricing cache expired these models were priced at $0; report tables also gain the "Opus 5.5" short name. Ported from upstream `752d7f1`, `07439a4`.
- **Grok spend is recovered even when the unified log is missing.** A missing `unified.jsonl` used to return nothing, dropping every per-session `updates.jsonl` cost; unchanged logs now reuse the previous result. Ported from upstream `e1844a2`, `c9f3df7`.
- **Terse-mode and resume hook fallback text now matches the UI strings.** The built-in text shown when the sidecar is missing had drifted from `i18n.json`; installed hooks refresh on next launch. Ported from upstream `81de184`, `2b00fdb`.
- **Reports no longer re-parse every file when there are many sessions.** The report parser's file cache limit rises from 512 to 4096. Ported from upstream `c88b0ad`.

### Documentation
- **README now explains how to get past SmartScreen on first launch.** Ported from upstream PR #145.

### Changed
- **Direct dependency floors aligned with verified releases.** Dependency freshness review upgraded `ruff` (`>=0.16.5` → `>=0.16.8`) and `pyinstaller` (`>=6.22.2` → `>=6.22.3`) alongside lockfile updates, with zero new findings across 208 source files and all gates passing.

## [0.42.1] - 2026-09-19

### Fixed
- **Switching accounts no longer reuses the previous account's quota cache.** Claude Code tags `cachedUsageUtilization` in `~/.claude.json` with `accountUuid`. Previously `usage_client.py` did not compare this against `oauthAccount.accountUuid`, so switching accounts via `/login` on Windows reused the former account's percentage. Ported from upstream `f435f13`.
- **Claude settings now accept UTF-8 with BOM.** Windows text editors may save `settings.json` with a UTF-8 BOM (`\xef\xbb\xbf`), causing `json.load()` failures. `setup_hook.py` now opens settings using `encoding="utf-8-sig"`. Ported from upstream PR #139 (`96ed3f7`).
- **Weekly burn-rate warnings now require dual speed thresholds and safety margin.** Extrapolating only a 30-60 minute window over 7 days produced frequent false warnings during short coding bursts. `assess_weekly_quota()` now requires both short-window and weekly-average exhaustion before reset (with a 1-hour urgent branch) plus an 80% reset-time margin before alerting, with updated warning text. Ported from upstream PR #138 (`d964f8d`, `d99dbbc`).
- **No more console windows flashing during startup and everyday use.** The app has no console of its own, so every call to `git`, `claude`, `clip`, or the Antigravity CLI popped a black window on Windows -- once per project lookup, once per quota poll, adding up across a session. Only 1 of 17 spawn sites suppressed it; all of them now go through `creation_flags()`, and an AST scan test keeps new call sites from slipping through. Ported from upstream `2a1996e`.
- **Fixes to the status-line forwarder now reach installed copies too.** Self-heal refreshed only the status line; the forwarder updated on reinstall alone.
- **An over-long tray tooltip no longer stops the panel from updating.** Windows caps `szTip` at 128 characters and pystray raises past that, from inside the refresh path — four provider rows with localized window titles reach it. The tooltip is now truncated to 127 characters with an ellipsis. Ported from upstream `8eacc3b`.
- **The status line no longer prints a unit that does not exist.** `999,500`–`999,999` used to render as `1000k`. The thresholds are now the actual rounding boundaries (`999,500` for `M`, `999,950,000` for `B`), and a `B` tier was added. `ui/tables.py` was fixed for the same class of bug earlier; this covers the two status-line scripts. Ported from upstream `45b27ee`.
- **Terse mode no longer overrides an explicit request for detail.** The reminder injected after every message now yields when you ask for a full explanation, and the opening instruction no longer permits sentence fragments, which flattened explanatory answers. Ported from upstream `93b2f19`, with both languages rewritten in this fork's own wording.
- **Status-line fixes now actually reach the installed copy.** `setup_hook` decides whether to replace the copy under `~/.claude` by comparing versions, so a fix that changes the file without bumping its version ships to nobody. The versions now move together, and a test pins the constant to the file it installs. Same lesson as upstream `144ecac`.
- **Grok spend is no longer stuck at `$0.00`.** Costs are now read from `costUsdTicks` in each Grok CLI session's `updates.jsonl`, and requests that have rolled out of `unified.jsonl`'s window are restored as their own entries. Ported from upstream `784eeb9` / `7a78e64` through a mechanical rewrite verified byte-for-byte.
- **The offline price table now covers Codex and newer Claude models.** When the online price table is unavailable, `gpt-6-astra`, `gpt-5.6-terra` / `sol` / `luna`, `gpt-5.5`, `gpt-5.4-mini`, and `claude-mythos-5-1` no longer cost zero. Ported from upstream `47b0a64`.
- **Rounded token counts no longer produce the nonexistent `1000.0K` or `1000.0M` units.** Formatting thresholds now match the actual rounding boundaries: `999,950` becomes `1.0M`, and `999,950,000` becomes `1.00B`; regression tests cover both boundaries. Ported from the formatting half of upstream `d665d67`.
- **Manual release-asset rebuilds now require the tag's full commit SHA.** `workflow_dispatch` has a required SHA input and checkout is pinned to `refs/tags/<tag>`; if the checked-out commit differs from that SHA, the job stops before dependency installation or build instead of letting a moved or mistyped tag overwrite existing assets via `--clobber`.

### Changed
- **The tray's text building moved to `tray_text.py`.** `tray_icon_style` and `build_tooltip` are pure functions; moving them out brought `wintray.py` down to 1,816 lines, and its guarded ceiling was lowered to match. No behavioural change.

### Documentation
- **The project site now reports the correct four panel themes.** English and Traditional Chinese metadata, feature cards, and gallery copy still said ten; they now match the shipped Classic, Catppuccin, Stained Glass, and Origami themes.

## [0.42.0] - 2026-09-01

### Added
- **A fourth local quota card for Grok CLI.** Reads the weekly credit snapshot (`billing: fetched credits config`) and per-request tokens (`shell.turn.inference_done`) that Grok CLI already writes to `~/.grok/logs/unified.jsonl`. Does not start grok or call an xAI usage API. That source has no session / burn-rate data, so the card shows a single weekly bar; per-request tokens fold into the panel's today cost/spend. Wired into all four themes, Hide Sections, the tray tooltip, card drag regions, and card order. Taken from upstream `505336f` / `74ad95f` / `5463cd3` / `32da5ab`, plus the Windows drag-region gap from `1cc5929`. The card stays hidden when `~/.grok` or a current-week snapshot is missing — the same "no data, no slot" contract as Antigravity.
- **Scheduled dependency freshness check.** `tools/check_dependency_freshness.py` takes every direct requirement declared in `pyproject.toml` -- runtime, extras, dependency groups, build backend -- and compares it against the current PyPI release. `.github/workflows/dependency-freshness.yml` runs it on the 1st of each month at 11:00 Asia/Taipei, opening or updating a single reminder issue when something needs attention and closing it when nothing does. Dependabot watches the lock move; it cannot see a declared floor that has quietly aged -- the first run found five (pillow, pywebview, pyinstaller, ruff, mypy). The script changes no files and never inspects the installed environment; it compares declarations only, at the precision each one states -- `>=5.4` is compared on major and minor, so 5.4.1 is not a standing false alarm. Contract tests live in `tests/test_dependency_freshness.py`.

### Fixed
- **The per-message terse reminder hook was never updated once installed.** `_self_heal_terse_reminder()` only checked whether the script or the UserPromptSubmit entry was *missing* and returned early when both existed, so an installed-but-stale copy stayed stale forever and upgrading agentdeck never delivered a newer reminder. The other three hooks in the same `session_hooks.py` (SessionStart terse, Codex terse, resume) already compare versions, and `usage_terse_reminder.py` already carried a `__version__` that nothing read. Adds `TERSE_REMINDER_HOOK_VERSION` and `_installed_terse_reminder_version()`; the restore path for a missing artifact is unchanged, with a new "present but stale" branch that reinstalls and logs `update_terse_reminder_hook`. Taken from upstream `1ec6fe4`.
- **The terse-mode instruction contradicted itself: the same paragraph required a 🐾 in the opening greeting and banned emoji.** A second sentence banned tool-call narration outright, which collides with setups that ask for one line of intent before each tool run. Both are rewritten: emoji are banned in the body but allowed in the opening greeting, and reciting tool names stays discouraged while a single line of intent before running a tool is explicitly fine. **Both copies had to change** — `_DEFAULT_INSTRUCTION` in `usage_terse_mode.py` is only the fallback; the text that actually reaches the model is `terse_mode_instruction` in `i18n.json`, which `_write_terse_sidecar()` writes to `~/.claude/agentdeck-terse-prompt.json` and `_load_instruction()` prefers. `TERSE_HOOK_VERSION` moves to 1.1 so users who already have terse mode on pick up the corrected text on the next self-heal. Taken from the prompt half of upstream `4222250`; the language-detection half does not apply here, because this fork's `_detect_lang()` already falls back to `_windows_system_lang()` and never defaults to English.
- **The Windows packager now asserts that the exe archive actually contains `wintray` and `tui`.** Upstream v0.29.34–36 renamed those modules into packages and left hidden-import names stale, so the shipped exe existed and died on launch with `ModuleNotFoundError` while `Test-Path` stayed green. This fork still uses top-level `wintray.py` / `tui.py`, so copying `wintray.app` / `tui.app` would break the bundle; the port is `c1b8d80`'s archive_viewer assertion with this fork's module names. `82895b6` is skipped because that bug does not exist here.
- **The suite read the operator's real usage data.** `test_report_today_uses_codex_token_count_deltas` asserts 65 tokens and read **21,786,335** on a machine that actually runs agentdeck: it redirected `SESSIONS_DIR`, but `codex_loader` also has `ARCHIVED_SESSIONS_DIR`, and `_seed_caches_from_disk()` reloads real entries from `~/.agentdeck/codex_jsonl_cache.json` before anything is parsed. CI stayed green throughout -- a fresh runner has neither `~/.agentdeck` nor `~/.codex`. `tests/conftest.py` gains an autouse fixture that points every provider and adapter source directory and disk cache (including the constants the adapters capture at import time) at a per-test temporary directory and resets the seeded flags, so missing one fails closed and empty rather than reading somebody's data. `tests/test_operator_data_isolation.py` pins each of those constants, so a new un-isolated path fails the suite.
- **A JSONL line had no size limit, so one bad line could take the process down.** Session logs are written by other programs and are not trusted input, yet every read path called `readline()` and allocated whatever the line happened to be. A new `jsonl_limits` module caps a line at 64 MiB -- upstream picked that from measured data where the largest real line was 23 MB -- and an oversized line is now drained, logged as a warning, and skipped while the rest of the file still parses. `json.loads` also raises `RecursionError`, not `JSONDecodeError`, on deeply nested input; four parse sites caught only the latter, so one nesting bomb made a whole log unreadable. Both are fixed, taken from upstream `2588cc0`.
  One thing this fork does differently: the incremental caches in `history_loader` and `codex_loader` keep a rolling digest of the confirmed prefix and re-verify it by hashing the file from offset 0 on the next run. Porting upstream's version as-is advances the confirmed offset past a drained line without hashing the bytes that were skipped, so the stored digest disagrees with the file forever -- entries stay correct, but the incremental path silently degrades into a full re-parse on every run. `read_bounded_jsonl_line` therefore takes an `on_skipped_bytes` callback, and those two call sites pass `digest.update`; `test_skipped_oversized_line_keeps_the_incremental_cache_usable` fails without it.
- **Claude Code quota and reset information now follow local history for Claude Desktop-only use.** Desktop runs Claude Code in stream-json mode and does not refresh the terminal-only statusLine hook, so agentdeck previously kept replaying an old `agentdeck-status.json`. It now reads the local `plan-usage-history.json` that Desktop keeps current, shows the source age, and estimates the five-hour and seven-day windows from same-organization usage drops. Estimates are explicitly marked with `about`, and the UI still shows `--` when there is not enough evidence. A manual refresh requested while another refresh is busy is coalesced into one trailing refresh instead of being dropped; no Anthropic usage API is called.
- **Upstream correctness and safety fixes are included.** Hook ownership now matches complete script filenames, so `agentdeck-statusline-pro.py` and backup files are not mistaken for replaceable agentdeck hooks. The HTML report counts unlisted tokens in the project donut's Other slice, keeps month labels after spacing collisions, and excludes an in-progress week from week-over-week comparisons. The Antigravity statusline also avoids repeating a reasoning-effort suffix already present in the model name.
- **A share export with "mask project names" ticked still carried every real project name.** `downloadHtml` serializes the whole DOM, and the unmasked CSV was a constant inside the report's own script -- so it left with the supposedly masked file, and the report's built-in CSV button handed the real paths back to whoever received it. Both payloads now live in their own `application/json` nodes; a masked export drops the unmasked one and the script falls back to the masked payload.
- **The donut legend and the insight sentences were out of reach of masking.** The legend is `.lg-name` and an insight names a project mid-sentence; neither is a `.name`. They are now marked at render time with their **rank** (`data-mask-index`) rather than their name -- a name parked in an attribute leaves with the export just as surely. Table, legend and insights now number the same project the same way.
- **The tray tooltip disagreed with the panel.** `build_tooltip` showed `100 - used%` while the panel shows used%: hovering the icon and opening the panel answered the same question with different numbers. The long-missing Antigravity section is in, Claude's session and weekly rows are merged onto one line like Codex, and `hide_claude` now hides Claude from the tooltip too.

### Changed
- **`ruff` floor 0.16.4 -> 0.16.5**, lock moved with it. The only REVIEW UPDATE row in the dependency freshness check; the new release adds no findings across the 200 existing files and `dev_check.ps1` stays green (1537 passed).
- **Terse mode now asks for plain language, not just short replies.** The instruction only asked for brevity, so replies got shorter by turning into jargon — terse but unreadable. Adds three checkable rules: pick the everyday word over the jargon one ("save it first", not "persist it first"), gloss an unavoidable technical term once on first use in eight words or fewer, and close with what you did, whether it worked, and what to do next. The per-message reminder hook grows by two words, so its measured per-turn saving is unaffected. Taken from upstream `ec89500`.
- **Declared dependency floors now match what is actually tested.** The first freshness run found five stale floors, of two different kinds. `pillow` (declared `>=11.0.0`, locked at 12.3.0) and `pywebview` (declared `>=5.4`, locked at 6.2.1) were declarations lagging reality rather than missed upgrades; they become `>=12.3` and `>=6.2`, so the declaration names the version the suite actually runs against. `ruff` 0.16.0 -> 0.16.4, `mypy` 2.3.0 -> 2.3.1, and `pyinstaller` 6.21.0 -> 6.22.2 were genuinely behind and move in the lock as well. The newer ruff and mypy report nothing new across 189 files, and `dev_check.ps1` passes (1446 tests).

## [0.41.5] - 2026-08-18

### Fixed
- **The burn rate never decayed after you stopped working**: the denominator spanned first-to-last entry, which leaves out every idle minute after the last one. Reproduced locally: ten busy minutes (56,100 tokens) followed by a forty-minute pause still read 5,610 tokens/min (**Active**) when the true rate was 1,122 (Normal) — and it stayed there until the entries aged out of the one-hour window. It is now measured from *now*.
  - The existing tests never pinned "now" and so silently depended on the old denominator; they now freeze it to preserve what they were actually testing. Two new tests pin **the same data** read two ways — mid-burst and forty minutes later — because guarding only one side would let the fix degrade into "never reports a busy machine".
- **The origami panel's reset time was unreadable over the bottom-right fold**: measured **WCAG contrast 1.63** between the text colour and the darkest part of the fold (AA wants 4.5 for small text). A dark glyph over three stacked light shadows measures **12.11** and stays readable over anything.

### Changed
- **A consistency gate for the panel registry**: panel id, i18n key, HTML filename and initial height all live in one source, `panels/registry.py` — but the one thing it cannot verify about itself is whether the filename still points at a real file. Three tests now cover it: heights extended to the talent market, every registered HTML file must exist, and no orphan height may survive for a panel that no longer exists (removing nine themes in v0.40.0 is exactly that risk).

## [0.41.4] - 2026-08-14

### Security
- **The update prompt's URL can no longer point outside this repository**: `update_checker` checked only for `https://`, which measurably let through `https://evil.example.com/phish` and the look-alike `https://github.com.evil.example/SanHsien/agentdeck`. That address is **shown in the update dialog** as the thing to trust, and one click hands it to `webbrowser.open()`.
  - The endpoint it comes from is hard-coded to this repository, so the prefix is known exactly; pinning it to `RELEASE_URL_PREFIX` blocks all four attack shapes.
  - Why no test caught it: the guard's regex only matches **literal** strings, and this URL is a variable. A new test now accounts for every non-literal `webbrowser.open` call — adding one means declaring its validation.
  - The existing tests used `https://example.test/release`, a shape that endpoint can never actually return, which is exactly what hid the scheme-only check. They now use the real shape.
- **The menu-link guard checks every URL**: it used to filter on "contains github.com" before checking, so a link pointing anywhere else was skipped entirely — exempting precisely the URLs most worth objecting to. (Same root cause CodeQL flags as `py/incomplete-url-substring-sanitization`.)
- **Every CI action is pinned to a commit SHA**: `upstream-check.yml` was the last one unpinned; it now uses the same checkout SHA the other workflows already carry.

## [0.41.3] - 2026-08-14

### Fixed
- **Alert suppression could never clear an alert (a regression this project introduced one release ago)**: after the move to `components.json` the payload no longer carries `incidents` at the top level, so the "clear the alert once every incident has sat in monitoring for four hours" rule was unreachable and only the 24-hour fallback remained — the banner stayed up about twenty hours too long. Verified against the live feed: `components.json` has only `['components']`.
  - On the Codex side it had **never worked at all**: OpenAI's `summary.json` is `['components','page','status']` and has never carried `incidents`.
  - The incident endpoint is now called only when that refresh went to the network *and* a component is already abnormal; an all-operational refresh stays a single request. It uses `incidents.json` rather than the more obvious `incidents/unresolved.json`, which OpenAI answers with a **404** (verified).
  - The test double now splits the payload across two endpoints the way the provider actually does. Serving both from one response is exactly why this regression passed every test.
- **A path containing `&` (or similar) cut the hook command in half**: `list2cmdline` only quotes for spaces and quotes, so `C:/Users/R&D/...` came out bare. Measured across all three shells that run these hooks: unquoted gives cmd.exe rc=1, Git Bash rc=127 and PowerShell rc=1; quoted gives rc=0 in all three.
  - This path is shared by **every** hook (statusLine, forwarder, resume, terse, Antigravity), and the only symptom is a status line that silently never appears. An account or company folder named "R&D" is enough to trigger it.

### Changed
- **The offline pricing table now records when it was checked**: it is hard-coded with no version information, so a vendor price change makes every cost silently wrong with nothing able to say how stale the numbers are. Adds `FALLBACK_PRICING_AS_OF` and names the bare 1.25 / 0.1 constants in `calculate_cost()` (they are Anthropic's ratios and are not guaranteed correct for other providers).

### Documentation
- **All 57 pending upstream commits reviewed and recorded**: 16 are merge commits carrying no independent change; the remaining 41 each have a decision and a reason in the Skipped table in [`docs/UPSTREAM.md`](docs/UPSTREAM.md). Seven items are explicitly recorded as wanted future work: taskbar progress, Action Center notifications, a Per-Monitor-v2 DPI manifest, file-event-driven refresh, the system accent colour, SLSA/SBOM, and the `usage status` subcommand.

## [0.41.2] - 2026-08-14

### Fixed
- **Window size and position are now applied on the UI thread**: pywebview runs every JS message on a fresh worker thread (`js_bridge_call` does `Thread(target=_call).start()`), and its `resize()`/`move()` read WinForms `Location`/`Width`/`Handle` and call `SetWindowPos` with nothing marshalling them. The panel reports its own height along that path continuously, so the window's geometry was being read and written from arbitrary threads all day.
  - WinForms raises on a cross-thread access only when **a debugger is attached**; otherwise it is simply undefined behaviour — no exception, no log line, just an occasional wrong size or a move that does not take. Exactly the shape of a bug nobody can reproduce.
  - Geometry changes are now queued and run on the UI thread via `BeginInvoke`, and become no-ops once shutdown starts. Verified against a real WinForms window: `InvokeRequired` is True on the worker thread and False inside the mutation, and the resize takes effect (444×333 logical → 999×749 physical at 225% scaling).
  - That measurement also revealed pywebview's own `loaded` event does **not** fire on the UI thread either, so `on_loaded()`'s re-placement was a second instance of the same bug. It is covered too.
- **Codex quota no longer rescans `~/.codex` twice per refresh**: `codex_rows()` enumerated every jsonl itself when it had no scan to work from, and the controller then walked the same tree again. Measured on 54 session files here: 237 ms cold versus 142 ms.

- **The Codex service banner had always read unknown**: status now comes from `components.json`. OpenAI's `summary.json` returns only the first 25 components; there are 34, and `Codex API` sits at 27 — so it was never found, and a missing component is indistinguishable from a healthy one to the caller, which is why nothing ever reported an error. The Claude side moved to the same endpoint.
  - A test that **asks the real feed** came with it. Every existing test fed a hand-written payload, which is exactly how the whitelist drifted away from the provider unnoticed. It skips when the feed is unreachable — somebody else's outage should not turn our CI red.
- **A Chinese system launched from Git Bash came up in English**: Git Bash and MSYS inject `LANG=en_US.UTF-8`, which describes the shell rather than the user, and it outranked the system UI language. Reproduced locally: the system is zh-TW and `detect_lang()` returned `en`. Only the two explicit overrides, `AGENTDECK_LANG` and `TT_LANG`, are consulted now; everything else defers to the system setting.
  - The language lookup is copy-pasted into five standalone hook scripts (they must run on a bare system Python with none of our imports), so one missed copy means the app and the hooks disagree about what language the user reads. A sweep test now pins all six files.
- **Installing a hook with no Python quietly wrote a command that could not run**: with no usable interpreter the resolver returned the literal word `python`, and Claude Code showed an empty status line without reporting anything — invisible from both ends. Setup now stops and says why.
  - The check runs at the **install entry points only**. The `is_*_setup` predicates call the same resolver, and raising there would mean a machine without Python could not even open the menu — leaving the user unable to read the message telling them to install Python.

## [0.41.0] - 2026-08-13

### Added
- **The Antigravity CLI has a status line too**: the panel's existing "Terminal" switch now controls Claude Code and Antigravity together rather than gaining a second button. It shows the 5-hour and weekly quota, context usage and the model, and **makes no network calls** — agy feeds it the data on stdin.
  - Platform support was verified before touching anything: `agy.exe` contains the `"statusLine"` strings and the settings file lives at the same path on Windows. **Upstream hardcodes `/usr/bin/python3`**, which on Windows installs a command that can never run; the interpreter is resolved the same way the Claude hook resolves it.
  - Uninstalling **deliberately leaves the script on disk**: Antigravity reads its settings once at startup, so deleting it races any CLI that is launching, and that session shows a status line error for its whole life.

### Changed
- **The Codex status line gained the git branch and used tokens**: five segments become seven. Before touching the config, the installed codex-cli binary was checked for all seven segment identifiers — an unsupported segment renders as nothing at all rather than as an error.
  - The **upgrade-safety machinery** came with it: the installer used to treat *our own previous output* as the user's original setting, back it up, and then "restore" a status line they never chose on uninstall — overwriting the only copy of what they actually had. It now recognises its own past output, upgrades in place, and leaves an existing backup alone. Installed users are upgraded on next launch.

### Documentation
- Added [`docs/SIGNING.zh-TW.md`](docs/SIGNING.zh-TW.md): how to get the Windows executable code-signed through SignPath. Steps 1–3 need the maintainer personally (SignPath Foundation reviews the OSS application by hand and requires a named individual); 4–5 are repo changes.

## [0.40.1] - 2026-08-13

### Fixed
- **One large message could destroy the "time left" forecast**: the slope was computed per interval and merged with an EMA, giving the newest interval half the weight regardless of how long it lasted. Claude's percentage moves in steps, so one big message landing in a short polling gap produced an enormous instantaneous rate. **Measured**: after ten minutes of steady 0.5%/min, a single message adding 7% inside five seconds dropped the forecast from 32 minutes to **0.9 minutes** — the panel shouting that the quota was about to run out. It now uses the window's average slope. The same data reads 28 minutes, while a genuinely accelerating burn still warns early (measured: 10 minutes). (Ported from upstream `4eb0e5e`.)

### Changed
- **The executable now carries its version**: `agentdeck.exe` previously shipped with no version resource at all, so Windows' file properties tab was blank and a downloaded binary could not be identified without running it. The number comes straight from `pyproject.toml` rather than a second copy that can drift. (Concept from upstream `07812bb`; the SignPath signing itself was not adopted — it needs the maintainer's own application to the OSS programme, and upstream states the flow has not yet run in CI.)

## [0.40.0] - 2026-08-12

### Changed
- **Panels now share one behaviour core; a theme is its appearance**: the nine old themes came to 11,263 lines, 3,675 of them `<script>` that was **89–96% identical** between files — the only genuinely distinct part of a theme was its CSS, on top of ~350 lines of copied logic. That cost kept surfacing: removing the minimise button, the drag regions, the `data-i18n` contract each had to be done nine times, and the World Cup panel shipped with no Antigravity fields at all until someone grepped for them. The behaviour now lives in `panel_core.js` and a panel carries its own CSS and a few hooks.
- **Four themes**: Classic (default), **Catppuccin** (all four flavours — Latte, Frappé, Macchiato, Mocha — switchable from the tray), **Stained Glass** and **Origami**. The nine old themes are gone. Each new theme was checked for full Antigravity support before porting (19/13/17 references) so the World Cup situation could not repeat.
  - Anyone on an old theme lands back on the default automatically; nothing to do.

### Fixed
- **A panel that does not fit now scrolls instead of losing content**: the new panels pin `html, body` to `100vh; overflow: hidden`, so on a screen shorter than the panel every card was flex-shrunk and clipped its own last row — and `overflow: hidden` meant the clipped part was **unreachable**. Measured against the old panels: they did not clip, all four new ones did.
- **The window no longer covers the taskbar**: the height cap was applied to the work area and the title bar added *afterwards*, making the outer window taller than the work area by exactly one caption. The chrome is now subtracted before the cap, and the position is clamped by the outer height.
- **First-run placement anchors to the top of the screen**: the panel is a column taller than the work area, so anchoring it to the bottom pushed it off-screen and moved the title bar people grab depending on how tall the theme was. The side still follows the taskbar. Measured (logical pixels): window `(1315, 12, 1695, 900)`, work area `(0, 0, 1707, 912)`.

## [0.39.4] - 2026-08-12

### Fixed
- **A fat system prompt could pin the burn rate at Heavy**: the rate is total tokens divided by the span they cover, and the span had a one-minute floor, so a single `cache_creation` inside a very short window divided into a rate that read as sustained heavy burn. **Measured**: two messages thirty seconds apart, one of them carrying 20,000 cache-creation tokens, classified as Heavy — and the sprite ran accordingly.

  The floor now matches this project's own forecast threshold (`burn_rate.MIN_FORECAST_SPAN_SECONDS`, five minutes) rather than a second number written next to it: two answers to "how short is too short" drift apart eventually. The same data now reads Active, while twenty minutes of genuinely heavy burn still reads Heavy — a fix that only ever suppresses is indistinguishable from deleting the feature. (Concept from upstream `d92f683`.)

### Maintenance
- Upstream review advanced to `49a0dfa`. **The panel architecture has diverged**: since upstream moved its nine panels onto a shared core, even `classic.html` no longer defines `window.usageApplyState`, while all nine panels here still do. Every new upstream theme (Catppuccin, stained glass, origami) is therefore un-copyable — taking one as-is would give a theme that renders but never receives quota data and never reports its height. All three are recorded as one piece of follow-up work in `docs/UPSTREAM.md`.

## [0.39.3] - 2026-08-10

### Fixed
- **The About dialog could not be closed**: it was raised with no owner from a background thread, so Windows never gave it focus and it opened *behind* the window you were looking at — pressing About looked like it did nothing. So you pressed it again, and **every press added another dialog**: measured, three presses produced three dialogs, each needing its own dismissal. That is what "it will not close" actually was.

  The dialog is now owned by the panel window and raised with `MB_SETFOREGROUND | MB_TOPMOST`, so it sits above the always-on-top panel and greys the panel out while it waits — visible, and obviously the thing to deal with. Only one native dialog can be open at a time. Verified on a real window: three presses now produce one dialog; the dialog's owner is the panel, the panel is disabled while it is up, and re-enabled when it closes.

  About also no longer blocks the panel's JS bridge thread, so the panel stays responsive while the dialog is open.

### Maintenance
- Native dialog handling moved to `win_modal.py`, bringing `wintray.py` back under its 1900-line ceiling rather than raising it. The lock is process-wide rather than per-object: there is one UI and one user, so a second modal is never the right answer.

## [0.39.2] - 2026-08-10

### Fixed
- **Anyone who sets `CODEX_HOME` saw an empty Codex card**: a second account, a containerised Codex — eleven paths in this app were hardcoded to `~/.codex`, so those setups read nothing, and **nothing reported it**: "Codex has no usage" and "we looked in the wrong place" render identically. Every one of them now goes through the new `codex_paths.codex_home()`. (Ported from upstream `ab03f92`.) The path constants are resolved at startup, so a changed `CODEX_HOME` takes effect on the next launch.

### Maintenance
- **The release workflow now guards the version number**: a mistyped tag — an older number, or re-cutting a version that has already been superseded — used to build all the way through, and the only symptom appeared on the user's machine, where the update check compares versions and quietly decides there is nothing to install. A version that is not strictly newer is now refused before the build. (Concept from upstream `45397d8`, **not copied**: their comparison set includes the tag being released, and this project creates the GitHub release first and lets the tag push drive the workflow, so copying it would have refused every release.)
- Upstream review advanced to v0.29.23. The `codex_otel.trace_safe` legacy query path is now documented in `CLAUDE.md` — and **measured rather than taken on trust**: on this machine that target accounts for 47 of 35,250 rows, all within one 52-minute window on 2026-08-05, while the table itself is still being written to. The shared panel core and two new themes are recorded as separate follow-up work; the remaining skip reasons are in `docs/UPSTREAM.md`.

## [0.39.1] - 2026-08-10

### Fixed
- **Two processes editing the settings file at once lost entries, and on Windows raised outright**: the self-heal log is a load → modify → save cycle, and every save is atomic on its own — **which is exactly what made it invisible**: no file is ever corrupt, the later writer simply serialises the copy it read before the first one landed, and the earlier entry disappears with nothing to show it existed. A new `settings_lock.py` (`fcntl` on POSIX, `msvcrt` on Windows) wraps the whole cycle, in its own lock file so a settings edit never queues behind the status line's several-times-a-minute refresh. (Ported from upstream `e16c5c0`.)

  Measured with four real processes writing five entries each: **20/20 kept with the lock, 5/20 without**. The unlocked run also raised `PermissionError: [WinError 5]` — on Windows `os.replace` fails while another process holds the target open, so the same bug is more severe here than upstream's description of it.

## [0.39.0] - 2026-08-10

### Fixed
- **The AI Talent Market said "component is not installed" every time it opened**: the roster is only read while that panel is the active one, but switching panels renders the page from **the state built for the previous panel**. Content therefore never appeared until the next background poll, up to 60 seconds later — indistinguishable, to a user, from a broken feature. Opening it now rebuilds the state first.
- **Card order was discarded wholesale whenever a quota source was added**: validation required the saved order to be exactly as long as the default, so a fourth card would have marked **every existing user's arrangement invalid and silently reset it**, with nothing to explain why. Only duplicates and unknown ids are rejected now; missing cards are appended. (Concept from upstream `1ac8961`.)
- **Writing a settings file that is a symlink replaced the link with a regular file**: `os.replace` swaps the directory entry, so anyone keeping `~/.claude/settings.json` in a dotfiles repo would find it quietly detached. The real path is resolved before writing. (Ported from upstream `e16c5c0`.)
- **The panel height table held stale values**: it is the size the window opens at *before* the WebView reports its real height, so wrong values cost a visible jump on every open. The numbers were **not copied from upstream** — those are macOS calibrations for different panels drawn by a different engine — but measured against this fork's own panels on Windows 11 at 225% DPI, reading the reported height before it is clamped.

### Changed
- **The AI Talent Market left the panel list and became its own tray menu item**: it shows role cards and install buttons and no quota at all, so listing it among the themes made that list lie about what it offers and let a user land in it by picking what looked like a skin. It is **deliberately never restored as the startup panel**: opening into it would hide the quota the app exists to show.
- **Removed the World Cup 2026 theme**: `world_cup.html` contains no Antigravity fields at all, while the other nine quota panels carry 24–33 each — anyone on that theme silently lost a whole source with nothing on screen to say so. Upstream is the same and has not fixed it. It also hardcoded `USAGE 2026`. The theme count goes from 10 to 9.

### Maintenance
- **Fixed a time bomb left in v0.38.0's tests**: `tests/test_autoresume_wiring.py` hardcoded its base time to `2026-08-09 10:00 UTC` while `tick()` reads the real clock. It was green the day it was written and went red a day later with no code change. The base is now relative to the real clock.
- The panel registry moved to `panels/registry.py`, bringing `wintray.py` back under its 1900-line ceiling rather than raising it; `wintray` re-exports the names explicitly so no import site moved.
- Upstream review advanced to v0.29.21. `e16c5c0` is only partly adopted — the cross-process lock for the self-heal log is still outstanding (Windows has no `flock`; it needs a shared lock module) — and the reasons for that and six other commits are recorded in `docs/UPSTREAM.md`.

## [0.38.0] - 2026-08-09

### Added
- **Resume work after the quota resets (off by default)**: when the 5-hour allowance runs out the work simply stops until the window rolls over. Enabled, agentdeck picks that work back up once the quota returns and reports the outcome as a system notification. Turn it on with `"auto_resume": true` in the preferences file; `auto_resume_trigger_pct` (default 95 — below it the session is not blocked, so nothing is scheduled), `auto_resume_weekly_ceiling_pct` (default 85) and `auto_resume_lead_seconds` (default 180) are tunable.
  - **Why the Windows scheduler rather than an in-process timer**: a sleeping machine freezes an in-process timer, and "nobody there all night" is the case this feature exists for. The scheduled task carries `StartWhenAvailable`, so a trigger missed while asleep runs on wake.
  - **Why an absolute stamp rather than watching the percentage drop**: the status file is only written while Claude Code refreshes its status line, so the numbers freeze once the machine goes idle. `resets_at` is an absolute stamp that stays usable in a stale snapshot, so scheduling keys on it instead of on a change in the figures.
  - **Weekly ceiling**: a resume fires on the 5-hour reset but spends the same 7-day allowance. Nothing is scheduled once the 7-day figure reaches `auto_resume_weekly_ceiling_pct`, so one night cannot consume the days after it.
  - The resumed run uses `claude -p` (non-interactive) rather than `claude --resume`: a scheduled task has no terminal and the interactive mode would block forever. The traces it is given — recent requests, commits, open to-dos — come from the existing session-resume extraction, so the two features cannot disagree about where work stopped.
  - The resume instruction tells the run to skip destructive or irreversible actions and to stop and explain rather than widen scope when the traces are too thin.

## [0.37.6] - 2026-08-08

### Fixed
- **Two error messages told you to run a command you do not have**: when the status line stops updating or the status file is missing, they said to run `python3 main.py --setup` — but you run `agentdeck.exe`, and the panel already has a "Set Up Status Line" button. They now point at that button. Same class of mistake as the `usage setup` text fixed in v0.37.1, which missed these two.
- **The talent market's empty state told you to "rebuild the .app"**: `.app` is a macOS artefact and this app is Windows-only; the same sentence also used "role marketplace", a term nothing else in the UI uses (every other `talent_*` string says talent market).

### Security
- **`SECURITY.md` now lists every outbound connection**: endpoint, when it fires, and the constant that governs it (`service_status.CACHE_TTL_SECONDS`, `pricing.CACHE_TTL_DAYS`, `update_gate.AUTO_CHECK_TTL_SECONDS`). The cadences were read out of the code rather than copied. It also states that every response is capped by `MAX_RESPONSE_BYTES`, that credential access is read-only and only for Antigravity users, and that `tools/check_upstream_updates.py` is a maintainer CI tool that is never distributed.
- **Explains why the `GOCSPX-` constant in the source is not a leaked credential**: under RFC 8252 an app installed on a user's machine cannot keep a client secret confidential, so it is a public client and not a security boundary. Something a secret scanner will flag has to ship with the reason it is not a finding.

### Maintenance
- **Added `tests/test_security_disclosure.py`**: "here is every endpoint this app contacts" is only worth claiming if something enforces it. The gate reads the URLs out of the code and requires each to appear in both language versions; exclusions match host+path rather than host, so `api.openai.com/auth` (a JWT claim key) cannot excuse the whole host.
- **Added 10 tests for `providers/agy_disk_cache.py`** — the only one of the three disk caches nothing tested. Its entire contract is "recover silently from anything", which is exactly the shape that hides breakage: a cache that stopped loading would look identical to a cold start and simply cost a re-parse every launch.
- Upstream review advanced to the tip `6a498ea` (including v0.29.19), realigning `last_reviewed` with `last_merged`; the eight commits not adopted are recorded individually in `docs/UPSTREAM.md`.

## [0.37.5] - 2026-08-08

### Security
- **A hostile repository could rewrite the status line**: everything after the ref name in `.git/HEAD` is attacker-controlled text, and `\x1b[2K\r` erases the whole line so the repo can print a forged quota reading in its place. The threshold is "unzip a repo, cd in, open Claude Code" — **no prior code execution required**. A stdlib-only `safe_text()` now filters the four external string sites (directory name, branch name, model name, update version). It drops control characters, not content: the forged text survives as inert content inside the branch field, which is the right boundary — a repo may have a strange branch name, it may not drive the terminal.
- **The update URL went to the browser without a scheme check**: a `javascript:` value could be assembled into the release payload. Only `https://` is accepted now. This matters especially here — v0.37.3 had just made that address the most prominent thing in the update prompt.
- **Five unbounded network reads**: `urlopen().read()` with no argument buffers whatever the endpoint sends. `pricing`, `service_status`, `update_checker`, `providers/agy_quota_probe` and `tools/check_upstream_updates` now read the cap plus one byte and refuse.
- **AI Council transcript directory permissions**: transcripts carry full conversation text and project paths. The directory is created with `mode=0o700` and files with `0o600`. This is **not decorative on Windows**: CPython 3.13 turns the mode into a real DACL — a directory created without it inherits `BUILTIN\Users:(RX)`, one created with it does not.
- **Shell interpolation in the release workflow**: `release.yml` had three `${{ }}` expressions inside `run:` blocks, and on `workflow_dispatch` `inputs.tag` is arbitrary text from whoever triggered it, in a job holding a write token. All of them now go through `env:`.
- **Redaction list gained `COOKIE`, `PRIVATE` and `PAT`**: `PAT` uses `(?!H)` to exclude `PATH` — adding it plainly would redact the PATH value out of every error message, and a filter that destroys diagnostics gets switched off rather than tightened.

(Ported from upstream `537e56f`; every item was reproduced locally before being changed.)

### Fixed
- **`pricing` and `service_status` still sent `usage/0.9` as their User-Agent**: the old product name, a version frozen at 0.9, and an identifier sent to external services. The branding gate added in v0.37.1 only inspects `i18n.json` and could not see it.

### Maintenance
- **Four `FakeResponse` test doubles took no argument to `read()`**, unlike the real `HTTPResponse.read(amt)`; adding the size caps broke 15 tests immediately. A double more permissive than the real interface hides every bug that lives on that interface.

## [0.37.4] - 2026-08-08

### Fixed
- **52 strings in the Traditional Chinese UI were actually Simplified**: "暂无数据", "加载数据…", "消息", "会话", "时间", "项目", "总Token", "限额" — across the TUI, the report, the panels and the setup messages. This fork ships only Traditional Chinese and English, Traditional is the default, and **no existing gate could see this**: the key is present, the value is non-empty, the format is valid — a string in the wrong script is still a perfectly valid string. One CHANGELOG line and four code comments were converted as well. (Ported from upstream `843505e`.)
- **The offline price table had stale Opus prices and no Opus 5 at all**: when the online table cannot be fetched the built-in one takes over, but `claude-opus-4-6`/`4-7` still read $15/$75 (now $5/$25), `claude-haiku-4-5` was 20% under, and `claude-opus-5` **was not in the table** — offline, Opus 5 quietly costed out at $0. The numbers were not copied from upstream but checked entry by entry against this machine's `~/.agentdeck/pricing_cache.json` (2,525 real LiteLLM rows); all 8 models now match it exactly. (Concept from upstream `c33e260`.)
- Corrected the 0.37.3 release date: it shipped 2026-08-06, not 08-05.

### Maintenance
- **Added a Traditional-script gate**, `tests/test_i18n_traditional.py`. It is a character blocklist, not a converter — it cannot know that "分布" should be "分佈", but a Simplified-only form fails the build the moment it reappears. Characters shared by both scripts (目, 置, 配, 段, 消, 加, 字, 周, 布, 余, 退) are deliberately excluded, and a second test guards that exclusion: a check that cries wolf on correct text gets switched off rather than fixed.
- **Two checks added to the i18n key parity test** (concept ported from upstream `bc28b5a`, whose ja/ko data does not apply here): a present-but-empty value passes key parity yet ships a blank label, and a `{placeholder}` that drifts from English makes `.format` raise at runtime — for whoever happens to be reading in that language.
- Upstream review advanced to v0.29.18 (`73b71d4`); `86bde4a`, `57f207b` and two release chores were not adopted, with reasons recorded individually in `docs/UPSTREAM.md`.

## [0.37.3] - 2026-08-06

### Changed
- **The update prompt now shows only the version and the download address**, not the full release notes. A `MessageBoxW` has no scrollbar, so a whole changelog turned the dialog into a wall of Markdown the user had to read past to reach the buttons — and those notes are one click away on the page this very dialog offers to open. The prompt only has to answer two things: what is new, and where to get it.
- Removed `ReleaseInfo.body` and `UPDATE_PROMPT_BODY_LIMIT` along with it; their only reason to exist was the text just taken out.

## [0.37.2] - 2026-08-05

### Fixed
- **Quit did not actually quit**: `quit()` shuts the window down with `destroy()`, and `destroy()` fires `closing` just like the X does — so the close-to-tray handler added in 0.37.0 cancelled it. That left the worst possible state: the tray icon was already stopped and the window hidden, but the process kept running with **nothing to click and no way out**, while the single-instance lock told the next launch it was already running. `stopping`, which only `quit()` sets, now separates "the user pressed X" from "the app is going away".
- **Clicking the tray icon brought back only a taskbar button, needing a second click**: the title bar's minimize sets the window iconic *before* our handler hides it, so it ends up hidden and minimized at once. `show()` restores visibility but not the iconic state, which is why only a taskbar button appeared. `show()` is now followed by `restore()`; the order cannot be swapped, because `restore()` does nothing to a window that is still hidden.

### Maintenance
- `on_closing` moved into `panels/window_visibility.py` next to `on_native_minimize`, bringing `wintray.py` back under its 1900-line ceiling instead of raising the ceiling.

## [0.37.1] - 2026-08-05

### Fixed
- **Messages and dialogs no longer show the old product name**: the single-instance dialog read “usage is already running; click the usage tray icon”, and nine more strings carried the same leftover — the status-line-not-configured hint, the report footer and version line, five statusLine install/remove messages, the TUI title, the coexistence-mode explanation, and the Codex staleness tooltip. **English was the worst affected**: several of these had already been rebranded to `agentdeck` in Traditional Chinese while English kept the old name, so one sentence named two different products depending on the reader's language. The status-line hint also had its command corrected (`usage setup` → `agentdeck --setup`).
- **The report footer and the self-heal diagnostic hardcoded the product name**: `ui/html_report.py` and `session_hooks.py` wrote it straight into an f-string rather than going through i18n, so no check aimed at the translation bundle could see them.

### Maintenance
- **Added a branding regression gate**, `tests/test_i18n_branding.py`: de-branding has now leaked three times in the same way. The check is narrow on purpose — the product name is always lowercase, so only a standalone lowercase `usage` counts as a leak while title-case `Usage` stays legal as the ordinary English noun; the 11 keys that genuinely mean the noun are listed individually, so adding one is a deliberate act. A second test stops the allowlist outliving the strings it covers. Verified by injecting a leak and watching the gate fail.

## [0.37.0] - 2026-08-04

### Changed
- **The window now has a title bar, and both close and minimize go to the tray**: the panel used to be frameless, so minimizing meant a hand-drawn `−` button — a second set of window controls living outside the system's own. It now uses a standard title bar, and minimize, close and Alt+F4 all take the same path: hide the window, leave the taskbar and Alt-Tab, and let the tray icon be the single way back. **Closing does not quit the app**; the tray menu's Quit is the only exit, which is what makes a single press of X safe.
- **The in-panel minimize button is gone**: the title bar supplies minimize, so an in-page button was a second control for the same thing sitting directly under a real one. The `minimize` JS action and the `minimize_window` translation string were removed with it.
- **Maximize and resizing are disabled**: panel height is computed from content, so enlarging the window would only add empty space. `resizable=False` removes both the maximize button and the drag borders.

### Fixed
- **The title bar no longer eats the bottom of the panel**: `resize()` sets the *outer* size, so a framed window handed the content height it needs comes up exactly one title bar short and clips its own last rows. The caption and border height is now measured from the live window and added back (35 logical pixels at 225% DPI). It is not hardcoded: that delta moves with DPI and with the user's title-bar settings, and a wrong constant fails silently as a few missing pixels of panel.

### Fixed
- **Antigravity now honors `Retry-After` after HTTP 429 responses**: both seconds and HTTP-date values are supported, capped at one hour; stale cache remains available while requests are paused.
- **The final minute before a quota reset no longer reads “Resets in 0m”**: it now says “Reset imminent” and suppresses a burn warning that is no longer actionable.
- **Preferences and window-keeper state corrupted into non-UTF-8 no longer interrupt the app**: they follow the existing recovery contract and are treated as absent state.
- **Waste-diagnosis token estimates now account for CJK characters**: Chinese, Japanese, and Korean text is no longer underestimated by applying the ASCII four-characters-per-token approximation.

### Maintenance
- **Upstream review advanced through v0.29.16**: all 36 commits in `ec24f50..33641bc` were evaluated; 4 verifiable fixes were ported, 5 data-only syncs were auto-triaged by policy, and the other 27 skip decisions are recorded individually in `docs/UPSTREAM.md`.

## [0.36.0] - 2026-08-04

### Changed
- **Minimizing now goes to the tray instead of leaving a taskbar button**: the panel's `−` button called the native Windows minimize, so one window sat in the tray and the taskbar at once — two entry points behaving differently, taking taskbar room it did not need. It now hides the window, **removing it from the taskbar and Alt-Tab**, leaving the tray icon as the single way back. The position is saved first, so reopening returns it to where you left it.
- **OS-driven minimizes (Show Desktop, Win+D, taskbar right-click) land in the tray too**: the panel is frameless, but those system-level actions can still minimize it natively. Changing only the button would make one action behave two ways depending on how it was invoked.
- Reopening from the tray uses `show()` rather than `restore()` — `restore()` does nothing to a hidden window, which would make the tray icon look unresponsive.

## [0.35.0] - 2026-08-02

### Added
- **Windows panels gained window and product entry points**: every panel now has a native minimize button; the HTML feature menu and system tray menu gained About, showing the installed version and official GitHub website.

### Changed
- **Panel entry points now say what they do**: Switch Panel is now Menu, AI Council is available inside that menu, and the ambiguous Refresh Now action is consistently named Refresh Usage.
- **Roadmap work now uses Phase A–D ordering**: unfinished milestones are no longer bound to the v0.32–v0.35 numbers already used by real releases, preventing plans from being mistaken for shipped release contents.

### Fixed
- **Minimized panels now restore from the system tray**: the controller tracks the minimized state, so clicking the tray icon again restores the window instead of hiding a panel that was still marked visible.

## [0.34.0] - 2026-07-31

### Added
- **The panels and `--doctor` now share one health verdict**: a new `provider_probe` is the only place that turns files into facts, and both surfaces call it. They previously reached the same files through separate code, which is exactly how they drifted into describing one situation two ways — the thing the shared model exists to prevent. The panel payload carries `state`, `reason`, `nextStep` and `updatedAt` per provider, resolved through the same i18n keys. If collecting health fails the panel still renders: **a diagnostic must never be the reason a screen goes blank.**

### Tests
- **The symlink branch is now covered on machines that cannot create symlinks (P4)**: `Path.symlink_to()` needs `SeCreateSymbolicLinkPrivilege`, and checking the process token showed the privilege is **absent entirely** rather than present-but-disabled — so the only routes left are Developer Mode or elevation, both system settings for the maintainer to decide. The branch under test only asks whether `lstat().st_mode` is a regular file, so a new test makes `lstat` report `S_IFLNK` for a real, stale, name-matching file and walks the same branch, with a control proving the same file is deleted without the disguise. Directory, junction and symlink shapes are all covered locally now.

## [0.33.0] - 2026-07-31

### Added
- **The talent market supports Cursor**: `~/.cursor/agents/<id>.md`. Cursor documents the same markdown-with-YAML-frontmatter shape as Claude Code, so the renderer is shared — **rendering it as Codex's TOML would produce a file Cursor cannot read**. Detection is again the presence of `~/.cursor/`.

### Changed
- **Nineteen root modules grouped into packages by responsibility**: `providers/` (10 data sources and caches), `council/` (6 AI Council modules), `state/` (3 pure projections). The root drops from 56 `.py` files to 37. **Filenames are unchanged** and imports read `from providers import codex_loader`, so module names stay greppable. **Five hook scripts deliberately stay at the root** — they are copied into `~/.claude/` and run by the user's own `python3`, so making them package members breaks every installed hook, and no test would catch it.
- **The README's documentation index gained what it was missing**: Codex's review, AGENTS.md, NOTICE.md, and the release-evidence directory.

## [0.32.0] - 2026-07-31

### Added
- **The talent market installs into every AI tool this machine has**: it previously wrote only to `~/.claude/agents/`, so a Codex user could install a role and never call it. Roles now go to Claude Code (`~/.claude/agents/<id>.md`, YAML frontmatter) and Codex (`~/.codex/agents/<id>.toml`, a `developer_instructions` block). **The formats cannot be copied between tools**, so each is rendered separately; tools that are absent are left alone. Detection is the presence of the tool's own configuration directory.
- **Product roadmap**: added bilingual `ROADMAP.md` and `ROADMAP.en.md`, using v0.31.2 as the baseline to define priorities, milestones, exit criteria, measurements, and explicit non-goals from v0.31.x through v1.0. D-13 records the choice to establish a trust contract before expanding providers and features, and the bilingual parity gate now checks this pair too.
- **Four more persona packs, twelve more roles**: Writing Desk (technical writer, ruthless editor, localizer), Product Desk (scope cutter, user interviewer, positioning critic), Data Desk (SQL reviewer, metric definer, chart critic), Operations & Security (incident responder, threat modeler, dependency auditor). Five packs and fifteen roles in total, all bilingual.
- **The panel names the tools a role landed in**: a successful install deliberately shows no dialog, so without this the user cannot tell whether Codex received a copy.
- **A file size gate** (ported from upstream `8d26748`): `wintray.py` gets a 1,900-line ceiling. Upstream split the same kind of monolith twice and it grew back both times, because "keep it small" lived in a document with nothing enforcing it. **Lowering a ceiling is correct; raising one is how the policy dies.**
- **A Project Structure section in the README**: the 56 root `.py` files grouped, with the five hook scripts that **cannot move** called out.

### Changed
- **Ownership and drift are tracked per tool**: when one tool holds a same-named file we did not write, installing backs it up and names the tool; uninstalling refuses outright if **any** copy is foreign, because removing the ones we own and leaving the rest hands the user a half-removed role. Older state files still read correctly.
- **Corrected the upstream triage rule**: treating "every file is absent from this fork" as auto-skippable also discarded the **portable idea** behind a macOS-only fix, and porting ideas is what this fork is for. Only pure data churn is auto-skipped now; commits touching only code this fork lacks are listed as "worth porting?" with their paths, for a person to read.

### Fixed
- **Documentation state drift**: removed already-released v0.31.2 content that was still duplicated under `Unreleased`, and corrected the README comparison table to show that this fork does provide the AI Talent Market.
- **Tests wrote into the developer's real `~/.codex/agents/`** once installs became multi-tool; the fixture patched only the Claude path.
- **`persona_store` froze its target paths at import time**, which made them unpatchable and sent test writes to the real home directory. They are now built per call.
### Changed
- **Upstream tracking runs daily and triages irrelevant commits by itself**: upstream commits most days, and most of those are `chore: sync AI updates` (touching only the `ai_updates.json` this fork removed) or macOS-only fixes (touching `menubar.py` and friends, which this fork does not have). The checker now looks at what each commit touched and marks it ignorable only when every file is absent from this fork **and** none of them are additions — an addition always goes to a human, because that is what an arriving upstream feature looks like. An issue is opened only when the review group is non-empty, so moving from weekly to daily buys latency without adding noise. The rule is written down in `docs/UPSTREAM.md`.
- **CHANGELOG now defaults to Traditional Chinese**: `CHANGELOG.md` is the Chinese file and English moves to `CHANGELOG.en.md`, matching README, ROADMAP, CONTRIBUTING and SECURITY. The tray's Changelog menu item opens whichever matches the UI language. `docs/DEVELOPMENT` keeps English as its default — it is written for contributors, not users.

### Removed
- **Removed AI Update Daily; the menu now opens the changelog**: three quarters of that page was third-party tool news (Claude Code, Codex, Antigravity, GitHub CLI) curated by upstream in a **repository we cannot see** — content we could neither write nor fix, for a fork whose whole position is independent maintenance. The remaining quarter was this project's CHANGELOG rendered a second time. The tray menu now opens this project's changelog directly, in the UI language. `ai_updates.json`, `scripts/build_ai_updates.py`, `scripts/sync_ai_updates.py`, `docs/ai-updates/`, the scheduled workflow, and the ai-updates gate in both CI and `dev_check.ps1` are gone (five gates now). Also removed report styles and four i18n keys for a section no code had referenced in some time.

### Added
- **A shared `ProviderHealth` model**: Claude, Codex, and Antigravity now describe "is this data any good?" in one vocabulary — `ready` / `stale` / `missing` / `misconfigured` / `unavailable` / `error` — and every result carries a reason and a next step. Each provider used to decide for itself and disagree: Codex called data old after 15 minutes and Antigravity after 20, one returned `None` when healthy while another returned a dict, and `--doctor` printed a third set of phrases. `--doctor` is the first consumer; wiring the panels is ROADMAP v0.32.0. Rationale in `docs/DECISIONS.md` D-11.
- **`tools/verify_discussion_layout.py`**: opens a real WebView2 window and measures DOM geometry, turning "the dropdown is cut off" into a pixel count that can be compared between runs instead of eyeballed in a screenshot.
- **`scripts/package_windows.ps1`**: local releases and the release workflow now package through one script. CI zipped the directory while the local step zipped its contents, shipping two different layouts under the same filename.

- **`pyinstaller` is now in `uv.lock`**: it used to be installed beside the lock with `uv pip install`, so every `uv sync` deleted it and its six dependencies as extraneous and demanded a reinstall. The build tool's version is now pinned too, keeping CI and local builds on the same one. Rationale in `docs/DECISIONS.md` D-12.
- **The development guide covers checkouts inside a OneDrive folder**: use `UV_PROJECT_ENVIRONMENT` to keep the virtualenv out of the cloud-placeholder tree; `tools/dev_check.ps1` honours the variable.
### Fixed
- **Release version guard (P6)**: `build_windows.ps1` clears leftover `*.egg-info` before building and checks `agentdeck.exe --doctor` against `pyproject.toml` afterwards, failing the build on a mismatch; the release workflow additionally checks the tag. A stale egg-info makes `importlib.metadata` resolve first and shadow the pyproject fallback, which really did produce a `0.31.2` tree stamped `0.31.1`. A fresh CI checkout has no egg-info, so this only ever went wrong on the machine cutting releases.
- **AI Council participant cards clipped vertically (P5)**: once the controls wrapped to a second row the cards got taller, but `.controls-scroll` still had `min-height: 0`, so at 900×640 the model and persona dropdowns sat 24px below the fold. The scroller now reserves room for the section heading plus one whole card, and `.setup` gets more height. Verified on a real-hardware matrix of three DPI settings by two window sizes; evidence in `docs/release-evidence/2026-07-31-discussion-layout.md`.

## [0.31.2] - 2026-07-31

### Fixed
- **The update check now looks at this fork**: `update_checker.py` queried upstream `aqua5230/usage` for the latest release, so it would have told users to update to a different project's version. The User-Agent is now `agentdeck/<version>`, and unit tests pin both the URL and the header.
- **Removed an install script that downloaded upstream code**: `scripts/install-hook.sh` fetched `usage_statusline.py` from upstream's raw URL into the user's `~/.claude/`. It was a bash script for macOS `.app` users — unreachable on this Windows-only fork, and it would have installed upstream's code on a user's machine.
- **AI Council participant cards were clipped at the default window width**: `participant-head` packed the badge, name, moderator toggle, and two fixed 128px controls into a single row, which squeezed the model name out at 900×640. The controls now wrap to a second row when the setup column is narrow. **Re-verified on real hardware and only partly fixed** — the name is readable and the horizontal scrollbar is gone, but the taller two-row card now clips the dropdowns vertically; see P5 in `REVIEW_Claude.md`.
- **A misplaced test assertion**: adding the reflow test moved `test_drain_limit_and_shared_serializer`'s `EVENT_DRAIN_LIMIT` assertion onto the end of the new CSS test. Both still passed, so no gate could catch it; the assertion is back where it belongs.

### Changed
- **CI now matches the local gate**: `check.yml` gained the bilingual document parity and AI Update Daily freshness checks that previously ran only in `dev_check.ps1`, and both CI and release run `uv lock --check`. The local gate goes from four steps to six.
- **Switched to a uv virtual root instead of declaring a wheel build**: dropped the stale `[build-system]` and `[tool.setuptools]` py-modules list (which still named renamed modules) in favour of `package = false`. Release artifacts are built by PyInstaller. The version now comes from the existing `pyproject.toml` fallback path, verified.
- **`REPO_REVIEW.md` is now `REVIEW_Claude.md`**: Claude and Codex each keep their own review (`REVIEW_Codex.md`), and record their opinion of the other's changes in their own file.

## [0.31.1] - 2026-07-30

### Fixed
- **Platform and product name across the landing page and READMEs**: titles, taglines, the nav brand, install cards, and feature cards still said "usage" and "macOS menu bar". The "5-language interface" card was outright false — this fork ships two. Everything now describes a Windows tray app with two languages; both language tables hold 73 keys and render with no stale terms.
- **Download filenames**: the READMEs still named `usage-windows.zip` and `usage.exe`, while the build script has been producing `agentdeck-windows.zip` and `agentdeck.exe` — following the instructions found nothing.
- **Dead footer links**: OpenSSF Best Practices and Buy me a coffee both pointed upstream and had lost their hrefs; removed. Releases now links to this repository.

### Changed
- **Artwork de-branded**: `docs/hero.png` drops the original author's app icon and restates the lockup as agentdeck / Windows Tray App, with the backdrop rebuilt by harmonic inpainting so no patch seam remains. `docs/readme-logo.png` is a new original mark — a fanned deck of cards with a terminal prompt, drawn by `tools/make_logo.py` — and the favicon points at it; og:image and twitter:image point at the hero. Upstream's butler-cat scene art stays, used under AGPL-3.0 and credited in `NOTICE.md`.
- **Removed `docs/showcase.{en,zh-TW}.png`**: MacBook photos, unreferenced once the READMEs moved to the hero banner.

### Tests
- **`test_keeps_matching_directory_and_symlink` split three ways**: one test covered both a directory and a symlink, so a machine without symlink privilege lost both. The new junction case is a reparse point an ordinary Windows user can create (verified: no elevation needed, `lstat` reports `S_ISDIR`) and exercises the same "not a regular file, leave it alone" branch, so that behaviour stays covered locally; only the symlink variant is deselected by `tools/dev_check.ps1`.
- **AI Council window verified on real hardware for the first time**: `REPO_REVIEW.md` claimed this had been done, but nothing in the suite starts a GUI loop. Opening it confirmed the window builds, renders all four panes, and closes cleanly — and surfaced a clipped participant row at 900×640, now filed as P5.

## [0.31.0] - 2026-07-30

### Changed
- **Renamed to agentdeck**: "usage" described quota watching, but the app also runs a multi-model council, installs personas, generates reports, and drives terse mode — the name covered half of it. Everything a user touches moves: the executable, the statusLine hook and its status file, the settings key, `~/.agentdeck/`, `~/.agentdeck-reports/`, and the `AGENTDECK_*` environment variables. Internal module filenames stay `usage_*` deliberately; renaming those touches every import for no user-visible gain. There is no compatibility shim, so an existing install must be removed with the old build's `--unsetup` before installing the new one.
- **The panel's first-run corner follows the taskbar**: it was hard-coded to bottom-right, which is only near the notification area when the taskbar is at the bottom. Dragging and the remembered position are unchanged.
- **Development docs merged**: the two upstream macOS-oriented `DEVELOPMENT` files still described menu bar mode, `.app` packaging, and LaunchAgent. They are replaced by the accurate Windows pair, 644 lines down to 156.

### Added
- **AI Talent Market, reimplemented in the open**: upstream sourced its roles from a closed binary whose source and distribution repos are both 404 to anyone else and which only ever shipped for macOS — so the feature was unreachable from a public clone on either platform. `persona_store` replaces it: role definitions live in `personas/*.json` in this repository, install writes an ordinary Claude Code subagent to `~/.claude/agents/`, and hand-edits are reported as drift with a restore offered. An agent you already own under the same name is backed up before being replaced, and never deleted by uninstall.
- **Weekly upstream review**: upstream is still active, so a scheduled workflow reports commits newer than the `last_reviewed` marker in `docs/UPSTREAM.md` and opens one tracking issue. Adopting a commit advances both markers; skipping one advances `last_reviewed` and owes a row in the Skipped table, because a marker without a reason loses the answer to "why did we skip that?".

### Changed
- The AI Council window's neutral half moved to `discussion_assets`, leaving `discussion_window_win` as the pywebview host. The macOS host is gone.

### Added
- **Failed actions say so instead of failing silently**: installing the statusLine hook, toggling it, toggling session resume or terse mode, and generating a report all reported nothing when they failed. A failed hook install was the worst of them — the panel just showed `--` forever, which looks identical to having no data yet, so there was no way to tell the difference. Each now reports its outcome, with the underlying error where there is one.
- **The update prompt can skip a version again**: Windows only ever had a two-button dialog, so "skip this version" had nowhere to go. It is a three-button dialog now. Windows controls the button labels, so the message body spells out which button means what. Escape and the close button both defer rather than skip — suppressing a release because a dialog was dismissed would hide it for good.
- **Automatic daily update checks**: the README has always said usage checks GitHub at most once a day, but on Windows only the manual menu item existed. The daily check now runs, honouring the auto-check preference, the once-a-day interval, a recent "later" answer, and a skipped version.
- **Features explain themselves when switched on**: pystray menu items cannot carry tooltips, so the hover text upstream shows for Progress Concierge, Token Saver, and Keep Awake had nowhere to live. Each now explains itself once on enable, the way Keep Awake already did.

### Changed
- `update_gate` gained `UPDATE_DISMISS_SECONDS`, `dismissed_recently()`, `should_prompt()`, and `resolve_message_box_choice()`. The dismiss window and its check lived in `menubar.py` until macOS support was removed; putting them in a platform-neutral module means both the gating and the dialog-code mapping are unit-tested rather than only reachable by opening a dialog.
- Both READMEs now describe a Windows-only app: no Homebrew, no `.app`, no Gatekeeper or `launchctl` troubleshooting, and the AI Update Daily link points at this fork's own page.

### Removed
- **macOS support**: this fork is Windows-only, so the PyObjC menu bar (`menubar.py`), the WKWebView popover (`panels/web_panel.py`), the LaunchAgent login item (`login_item.py`), the py2app build (`setup_app.py` and the shell scripts around it), and the macOS CI jobs are gone, along with the PyObjC dependencies and the macOS locale probe. Nothing was ported in the process — `wintray.py`, `win_login_item.py`, and `scripts/build_windows.ps1` were already the Windows equivalents, so this removes redundancy rather than capability. The platform-neutral modules keep their historical `menubar_*` and `panels.*` names and are still load-bearing.

### Added
- **AI Council runs on Windows**: previously macOS-only. Its logic was already platform-neutral, so only the window shell was rewritten — a second pywebview window on the tray's existing GUI loop. Reachable from the tray menu.

## [0.30.0] - 2026-07-29

### Fixed
- **The Windows panel opens where you can see it on scaled displays**: pywebview calls `SetProcessDPIAware()`, so every rect Win32 returns — `SPI_GETWORKAREA`, `GetMonitorInfoW` — is in *physical* pixels, while pywebview's own `move()` / `resize()` / `x` / `y` are in *logical* pixels and apply the monitor scale themselves. The tray panel fed the physical work area straight into `move()`, so the coordinate got scaled twice. On a 3840x2160 display at 225% the panel was sent to x=3408 logical, which becomes 7668 physical — far off the right edge of a 3840px screen. The window did open; it just opened where nobody could see it, which also made the tray icon look like it was ignoring clicks (each click was really toggling an invisible window) and made a remembered position come back wrong. Work areas are now converted to logical pixels at the single point where they are read, using the effective DPI of the monitor the panel is headed for.

### Changed
- **The UI ships in Traditional Chinese and English only**: this fork drops the Simplified Chinese, Japanese, and Korean sections from `i18n.json` and from the four stdlib-only hook scripts that each carry their own copy of the language table. Locale resolution folds *every* Chinese locale — Simplified included — into Traditional Chinese, and everything else falls back to English, so no system ends up without a translation. Maintaining five hand-synced translations for a personal fork was cost without readers; two languages that stay correct beat five that drift. The landing page (`docs/index.html`), which carries its own translation table, was trimmed to match.

### Fixed
- **AI Council error messages are no longer shredded by unrelated environment variables**: when a CLI participant fails, its diagnostic text is scanned for the values of environment variables whose *names* look sensitive (`TOKEN`, `KEY`, `SECRET`, `AUTH`, …) and those values are replaced with `[REDACTED]`. The whole inherited environment is scanned, and the substitution had no minimum length — so a harmless flag matched on its name alone, such as Claude Code's own `CLAUDE_CODE_SDK_HAS_HOST_AUTH_REFRESH=1`, rewrote *every* `1` in the message and turned `CLI exited with status 1` into `CLI exited with status [REDACTED]`. Redaction now skips values shorter than 8 characters, which is far below the length of any real credential, so nothing that was actually protected before is exposed now.

## [0.29.8] - 2026-07-29

### Fixed
- **The Windows panel no longer snaps back to the primary monitor on every panel switch**: dragging the popover onto a second display and then switching panel style (or theme) forced it right back onto the primary monitor. Windows' `SPI_GETWORKAREA` API only ever reports the *primary* monitor's work area, and the window was clamped against that single rectangle on every reposition regardless of which monitor it actually lived on — so a window dragged onto a secondary display got clamped straight back onto the primary one the next time the panel reloaded. Placement now looks up the work area of whichever monitor the window's current (or saved) position falls on via `MonitorFromPoint`/`GetMonitorInfoW`, so a window on a secondary display stays there across panel switches. A related issue on a single monitor is fixed alongside it: switching panels reset the remembered content height to `None`, so the window was briefly clamped against each panel's near-fullscreen placeholder height (`PANEL_HEIGHTS`) before its real height was measured, which could shove a dragged window toward the top of the screen; the previous panel's measured height is now kept as the transitional estimate instead.

## [0.29.7] - 2026-07-29

### Fixed
- **The panel no longer leaves an empty strip at the bottom**: panel height came from a fixed per-panel constant, so any layout that rendered shorter than the registered value left dead space below the footer. The common trigger is Codex reporting only a weekly window with no 5-hour data, which drops a quota row from the card. The panel now measures its own natural height after each refresh and the window resizes to match, clamped to the usable screen area; the registered constants stay as the pre-measurement default and as the fallback when a measurement is unusable. A panel that deliberately leaves room for a full-window backdrop — World Cup's pitch is the only one — marks that region so it keeps its designed height instead of collapsing while the measurement releases the layout's height constraints.

## [0.29.6] - 2026-07-29

### Fixed
- **Claude Code panel no longer stays blank forever on Windows**: the installer picked whichever `python`/`py` `shutil.which()` found on `PATH` without checking it actually ran, so on any Windows machine without a real Python install, it silently wired the statusLine hook to Windows' non-functional "App Execution Alias" stub (the placeholder `python.exe`/`python3.exe` that Windows 10/11 ships by default to prompt a Microsoft Store install). The hook then failed silently on every refresh, `agentdeck-status.json` was never written, and the Claude Code panel showed `--` permanently — not a first-run loading state. The installer now actually runs each candidate with `--version` before trusting it, and skips any that don't execute.

## [0.29.5] - 2026-07-27

### Changed
- **AI Council spends less Claude quota per turn**: `claude -p` calls without an attached project folder used to omit `--tools` entirely, so Claude Code loaded its full built-in toolset — Bash, Edit, Write, and the rest — into every turn's input even though the council prompt already tells participants not to call tools. Calls now pass `--tools ""` when no project folder is attached, and every Claude call adds `--exclude-dynamic-system-prompt-sections` to keep the system prompt prefix byte-stable across turns for a better shot at Anthropic's automatic prompt caching. Codex and Antigravity participants are unaffected.

## [0.29.4] - 2026-07-26

### Added
- **Steer the council mid-discussion**: an opt-in "guidance between rounds" toggle pauses the session before every round after the first, so you can react to what you just heard — "we're single-host, no cluster" — instead of watching a debate run off in the wrong direction or stopping and restarting from scratch. The pause waits up to 5 minutes and is skipped automatically if left blank; the round then proceeds exactly as it did before.
- **See who disagreed, not just how many**: the consensus tally under the moderator's summary now lists each participant by name next to their stance, with dissenting and alternative positions colored so they stand out, instead of a bare "2 agree, 1 alternative" that meant scrolling back through the transcript to find out who.
- **The five debate tones now explain themselves**: a one-line plain-language hint appears under the tone picker — devil's advocate, for instance, now reads "the AIs will deliberately argue the opposite side to test whether a plausible conclusion holds up" — so a first-time user isn't left guessing how "adversarial" differs from "devil's advocate."

## [0.29.3] - 2026-07-25

### Fixed
- **The menu bar critters no longer cost a third of a CPU core**: the phoenix, dragon and lion each drove their own timer, and every single frame re-sent the whole status item title to AppKit — which re-typesets the entire string through CoreText and re-measures the item's width, asking the system for its preferred languages along the way. With all three animating at full speed that came to 60 full relayouts a second, measured at 30–33% of a core with the popover closed; the cost arrived precisely when you were busiest, since the critters only animate while you are burning tokens. They now share a single timer, the fastest frame interval widens from 0.05s to 0.10s (indistinguishable on an 18px sprite), and a tick where no critter advances skips the redraw entirely. The burn-rate lookup that used to sit on the animation path — stat-ing 2,858 history files on the main thread every time its 30-second cache expired — moved to the background refresh, and the menu bar's text and sprite fragments are now cached instead of rebuilt per frame. Same animation, measured 4.2–5.9%.

### Changed
- **A service alert the provider forgot to clear no longer sticks around**: a status page can leave a component marked as degraded long after the incident is over, and the panel had no way to tell that apart from a live problem. Two rules now retire such an alert, both limited to the mildest *degraded performance* level so a partial or major outage is never hidden. First, if every unresolved incident on the page has sat in *monitoring* — the provider's own word for "the fix is in, we are watching it" — for more than four hours, the alert is suppressed until something changes. Second, a status observed unchanged for more than 24 hours is treated as residue. The second rule times what usage itself has seen rather than trusting the page's own timestamps: on OpenAI's page all 25 components, the operational ones included, share one timestamp from over two weeks earlier, so that field records when a component was defined, not when its status last moved.

## [0.29.2] - 2026-07-25

### Fixed
- **The council consensus tally no longer drops opinions**: stance labels were only matched at the very start of a turn's first line, so a rebuttal that reached its label a few words in — or ended its first line with one — counted as unparsed and vanished from the count. The whole first line is now scanned, and a turn must name exactly one distinct label to be counted; a turn quoting several stays unparsed instead of having one guessed for it.
- **Every selected participant shows its check mark**: the "✓" marking a participant as joining the discussion is drawn as a CSS `::after` overlay, which never renders on a replaced element. It therefore appeared only on the seat whose avatar falls back to an inline SVG (Antigravity) and stayed invisible on the seats drawn from an image icon (Claude, Codex), making a fully selected line-up look half-selected. All three now host the overlay on a wrapper element.

### Changed
- **The disabled *start discussion* button says why it is disabled**: a line under the button now names what is missing — no topic, no participant selected, or a discussion already running — instead of leaving a greyed-out button and no explanation. The reason is tied to the button with `aria-describedby` and lives in a status region, so keyboard and screen-reader users get it too, not only whoever hovers.
- **The moderator star is tellable apart**: all three stars carried the same accessible name, so a screen reader could not say which seat was moderating. Each star now exposes its pressed state, and its tooltip reads *current moderator* or *set as moderator* to match.
- **Agreeing in a council rebuttal requires reasons**: a participant opening with the agreement stance must state what it reviewed, why it agrees, and what concerns remain, so consensus cannot be reached by rubber-stamping.
- Bumped `setuptools` to 83.0.0.

## [0.29.1] - 2026-07-25

### Added
- **Council participants can wear a persona from the AI Talent Market**: every seat now has a role picker next to its model picker, listing the specialists from your installed talent packs (contract review, front-end, security audit, and the rest). The role's expertise is injected as a prompt prefix, so the same CLI can sit in two seats wearing two different hats. Roles are grouped by talent pack in a collapsible picker — collapsed it shows only the pack names, so a 50-role list no longer scrolls off the screen. Role text is fetched from the talent-market CLI at runtime and is never bundled into usage itself.
- **Five debate styles for a council**: pick the tone every participant takes from the second round on — constructive consensus-seeking, adversarial fault-finding, collaborative gap-filling, Socratic questioning of assumptions, or devil's advocate. The stance label each participant must open with is preserved under every style.
- **Council consensus is counted, and can end the discussion early**: the stance labels participants open their rebuttals with are now tallied and shown above the summary. Turn on *end on consensus* and a discussion stops as soon as every participant in a round agrees, instead of burning through the rounds you budgeted for. A round where anyone failed to finish never counts as consensus.

### Changed
- **The moderator no longer sees who said what**: the transcript handed to the moderator is anonymized, so it cannot favor the answers its own CLI wrote. Participant names are restored before the summary reaches your screen and the exported Markdown, so you still read "Claude argued…" rather than "Participant A argued…". Participants' own words are passed through untouched — a discussion *about* Claude or Codex stays readable.

## [0.29.0] - 2026-07-25

### Added
- **AI Council**: a new menu-bar window that runs a multi-round discussion between Claude Code, Codex, and Antigravity (agy) on a topic you give it. Pick which CLIs join and which model each one uses (Opus / Sonnet / Haiku for Claude, Terra / Luna / Sol for Codex, a choice of Gemini models for Antigravity), set 1–5 rounds, and optionally have one participant write a closing summary as moderator. The setup panel collapses into a status bar once a discussion starts, so the transcript and summary panes get the full window height.
- **Council cost stays visible before you commit to it**: the estimate shown before starting now includes a token total, not just a CLI-call count, and turns amber with a plain multiple-of-two-rounds comparison once 3+ rounds are selected — every extra round costs more than the last, since each participant re-reads the whole transcript so far.
- **Council supports image attachments and an optional read-only project folder**: drag-and-drop or paste (Cmd+V) images into the topic box, and each participating CLI gets read access to them; a working directory can be attached so participants can reference real project files without write access.

## [0.28.21] - 2026-07-24

### Added
- **Service-status banners for Claude Code, Claude API, and Codex API incidents.** `usage` reads the public Claude and Codex Statuspage.io status pages and shows an orange-red warning banner at the bottom of a panel only when an affected service has an outage or degraded performance. It never calls an LLM usage API.
- **Service-status banners work across every panel with a footer.** Each panel uses warning colors matched to its own theme, and a banner for a tool is not shown when that tool's card is hidden.
- **Service-status banner text is available in all five UI languages.** Antigravity is not supported because it has no usable public status page.

### Changed
- **Rate and status information now sit side by side in the footers of all eight themed panels.** They now match the default panel instead of being stacked vertically.

### Fixed
- **Live usage-rate categories can distinguish heavy use again.** Heavy users previously remained permanently in Heavy because burn rate counted `cache_read`—a near-free prompt-cache reread that reflects conversation length rather than usage intensity—in its numerator. It now excludes `cache_read`, and the Idle / Normal / Active / Heavy thresholds have been recalibrated from 50 / 250 / 1000 to 500 / 2500 / 6000 tokens per minute.
- **Popover height now accounts for the service-status banner.** When the banner appears, the panel grows enough to contain it instead of squeezing its content.

## [0.28.20] - 2026-07-24

### Fixed
- **Auto-start 5-hour Session stopped firing at all after its first ping.** 0.28.17 swapped the keeper's elapsed-time throttle for reset-boundary deduplication, which only holds up while the boundary keeps moving — and it doesn't. The ping runs `claude -p` headless, which never triggers Claude Code's statusLine hook, so `agentdeck-status.json` goes on reporting the boundary that was already handled and the keeper wedges permanently. One machine went 23 hours with no auto-opened window while the cooldown-based Antigravity keeper kept working normally. The boundary check stays, since it is what catches a real rollover the moment it happens; a 5h5m cooldown is added alongside it as a second, independent way to re-arm once the payload has gone stale. Every existing gate is untouched, so a live window still never draws a spurious ping.
- **Orphaned temp files piled up in `~/.agentdeck/`.** Every atomic write unlinks its `mkstemp` file in a `finally` block, and that block never runs when the app is SIGKILLed or crashes mid-write. One install had collected 40 MB of them over twelve days, dominated by the large JSONL caches whose slow writes are the likeliest to be interrupted. Startup now sweeps `~/.usage` and its direct `*.d` children, deleting only regular files that match the `mkstemp` name shape and have gone untouched for 24 hours — long enough that a second usage process cannot lose a temp file it is still writing. Symlinks and directories are skipped no matter how well their name matches.

## [0.28.19] - 2026-07-23

### Added
- **Windows tray now has the same "Auto-start 5-hour session" toggle macOS has had.** Wires the existing `window_keeper` auto-ping logic into `wintray.py`, firing after each refresh; the toggle is in both the tray menu and the HTML panel menu, with Windows-specific enable instructions (Settings → Power & battery) across all five languages. Also adds real-world Windows install-path fallbacks for the `claude`/`agy` binaries.

## [0.28.18] - 2026-07-22

### Fixed
- **Antigravity quota showed a stuck, wrong percentage since the CLI's 1.1.5 update.** The Antigravity CLI moved its OAuth credential from a plain file on disk into the macOS Keychain (`security` service `gemini`, account `antigravity`, `go-keyring-base64:`-wrapped JSON) and switched its quota backend from `cloudcode-pa.googleapis.com` to `daily-cloudcode-pa.googleapis.com`. The card kept reading the now-abandoned token file, which silently refreshed against a stale grant and returned numbers that no longer matched the CLI's own `/quota` output. It now reads the Keychain entry first (falling back to the legacy file), and posts to the current backend.

## [0.28.17] - 2026-07-21

### Fixed
- **Classic popover no longer clips the Claude card when the footer status wraps to two lines.** Long status warnings (e.g. hook broken/restart) push the footer status pill onto a second line, adding roughly 30px the fixed popover height never accounted for; flex then squeezed the overflow-hidden Claude card and clipped its weekly reset row.
- **Auto-start 5-hour Session could silently skip a reset boundary.** The keeper's fixed 5-hour self-throttle was measured from the last ping's own timestamp, which could drift out of sync with the real quota reset boundary and occasionally skip a ping entirely — leaving the next window to start only once you talked to Claude yourself. It now dedupes by the actual reset boundary instead of elapsed time, so drift can no longer cause a miss.

## [0.28.16] - 2026-07-21

### Improved
- **Idle CPU and disk I/O cut significantly across the board.** History scanning now uses FSEvents-reported paths to stat only changed files instead of re-walking and stat'ing every Claude/Codex session JSONL (thousands of files) on every refresh tick; a full rescan still runs periodically as a safety net. Startup no longer unconditionally re-downloads the pricing table or checks for updates — both now respect their existing cache freshness windows. Codex rate-limit reads reuse the same file index instead of re-scanning session directories, and SQLite reads (thread metadata, rate limits) are skipped entirely when the underlying database file hasn't changed. The on-disk parse cache is now sharded into 32 buckets so a single active session only rewrites its own shard instead of the whole multi-megabyte cache file.

## [0.28.15] - 2026-07-19

### Changed
- **Auto-start is now one shared switch for Claude and Antigravity.** It starts both keepers together; users who previously enabled either individual switch are automatically treated as having both enabled.

### Fixed
- **Antigravity auto-start never fired, and the card showed a phantom countdown.** The Antigravity quota API reports a *sliding* reset time (always "in ~5 hours") while a 5-hour window is still untouched at 100% remaining. The 0.28.14 auto-start gate treated any reported countdown as "a window is already running", so it never pinged; it now treats 100% remaining itself as "no active window" (the 5-hour self-throttle still applies). The card likewise stopped rendering that placeholder as a live countdown — at 100% remaining it now shows "Quota full" until a real window starts.

## [0.28.14] - 2026-07-19

### Added
- **Antigravity can now auto-start its next 5-hour session.** A new opt-in menu toggle watches fresh, non-mock agy quota results and, when the selected model group's session is fully reset with no countdown running, dispatches one background `agy -p ok --model 'Gemini 3.5 Flash (Low)'`. It is off by default, self-throttles for five hours, uses only the local agy CLI, and shows the same Mac sleep warning as the Claude window keeper when enabled.

## [0.28.13] - 2026-07-18

### Fixed
- **Auto-start 5-hour Session now actually fires**: the `claude` CLI resolution list was missing `~/.local/bin/claude` (where the native installer puts it), so inside the `.app` bundle's narrow `PATH` the ping silently found nothing to run and gave up. Also hardened against a false "expired" read: the reset-time check now only trusts the live statusLine hook data source (fallback sources can default a missing `resets_at` to parse time, which the next refresh would misread as already-expired) and requires the expiry to be at least 2 minutes old before firing, filtering out that false positive without meaningfully delaying a real away-from-keyboard ping. Dialog copy from 0.28.12 also simplified — leads with "pauses on sleep, resumes on wake, nothing to manage" and routes the sleep-setting instructions through System Settings search (the exact pane/wording varies by Mac model and macOS version) with a fallback suggestion to ask Claude Code to walk through it.

## [0.28.12] - 2026-07-18

### Added
- **New opt-in menu toggle: Auto-start 5-hour Session.** When enabled, usage detects that your Claude 5-hour quota window has just reset and no session is currently running, then fires a single `claude -p ok --model haiku` in the background to immediately start the next window — useful if you're stepping away and want the next 5 hours counting down before you're back. Off by default; sends at most once per 5-hour window (self-throttled), never touches the Anthropic quota API, and silently no-ops if the `claude` CLI can't be found. Enabling it shows a one-time dialog explaining that it needs usage (and the Mac) to stay awake to fire — closing the lid always sleeps the Mac regardless of this setting.

## [0.28.11] - 2026-07-18

### Changed
- **The HTML usage report looks less like a template and reads more cleanly**: gold is no longer a blanket accent — it's now reserved for four focal points (headline tail, primary KPI number, the Wrapped kicker badge, the terminal cursor), with the contribution heatmap and donut chart moved to a cohesive teal/mauve palette instead. Fixed three alignment bugs: the KPI card grid now keeps a consistent rhythm across all six cards, the Wrapped section's total-token figure no longer overlaps the phoenix illustration at high digit counts, and the trailing metric card in that section no longer orphans onto its own row. Also cleans up several small "obviously AI-generated" tells: `transition: all` rules now list only the properties that actually animate, card/section borders read at a clearer contrast in both color schemes, disabled/active button states are now styled instead of falling back to defaults, motion respects `prefers-reduced-motion`, and the three share-dialog emoji icons are now matched-stroke SVGs.

## [0.28.10] - 2026-07-18

### Fixed
- **Switching panels no longer stalls the UI with a beachball**: cold-rebuilding a panel view (evicted from the small LRU cache) reread and reassembled its HTML from disk every time — now the assembled markup is cached per panel and only built once. Selecting a panel no longer forces `NSUserDefaults.synchronize()` on the main thread. Unchanged panel state is no longer redundantly re-serialized and re-injected when a switch triggers two refresh passes back to back. Evicting an old cached panel view from the LRU cache is now deferred off the click's run-loop turn instead of running inline with the new panel's setup.

## [0.28.9] - 2026-07-17

### Fixed
- **The Claude Code statusLine hook now works end-to-end on Windows**: four fixes land together. `setup_hook` now prefers an all-ASCII `python.exe` path (falling back to system PATH when the venv path isn't ASCII), since Claude Code on Windows fails to spawn statusLine commands whose path contains non-ASCII characters; `--setup` migrates existing non-ASCII commands. All five hook scripts now read stdin via `sys.stdin.buffer` and decode UTF-8 explicitly (and the forwarder pins `encoding=utf-8` on its subprocess fan-out), since Windows otherwise decodes the piped session JSON with the locale codepage, turning a cwd like `GitHub專案` into mojibake and silently breaking `agentdeck-status.json` writes. Hooks now fall back to `GetUserDefaultUILanguage` when no `LANG`-style env var is set (the Windows norm), matching the tray's existing language detection. `get_width()` now probes the real console width via `CONOUT$` + `GetConsoleScreenBufferInfo` instead of always falling back to a fixed 116 columns, restoring the `(left)` reset-time suffix on wide terminals. Non-Windows behavior is unchanged.

## [0.28.8] - 2026-07-17

### Fixed
- **The Windows tray no longer falls back to a stale quota cache when the hook already has live data**: a complete statusLine payload from the hook could still be overridden by the `.claude.json` fallback snapshot whenever its cached timestamp looked newer, even though that cache might describe a different or expired session; the tray now always prefers a complete hook payload, and the "complete" check itself is now stricter — malformed non-numeric percentages in the hook payload no longer count as complete, so a broken payload can't silently blank the quota by skipping the cache.
- **Windows tray history scanning no longer re-scans every Codex/Claude session log on each refresh tick**: `history_source_scan()` results are now cached for 30 seconds, removing the main source of UI jank in the tray.

## [0.28.7] - 2026-07-17

### Fixed
- **Claude quota now shows on Windows even when the statusLine hook never fires**: a Claude Code regression stops the hook from being invoked on some Windows setups, leaving the Claude quota card permanently blank. `usage_client.py` now falls back to reading `cachedUsageUtilization` straight out of Claude Code's own `~/.claude.json` when no `agentdeck-status.json` exists, so the card still populates.
- **Session hooks no longer break on non-ASCII (CJK) project paths on Windows**: the resume, terse-mode, and terse-reminder hook commands could point into the project or app-bundle source path, which failed to execute on Windows when that path contained Chinese/Japanese/Korean characters. Self-heal now normalizes these commands to their canonical `~/.claude/` targets, and the migration is idempotent — it no longer rewrites `settings.json` and appends a duplicate self-heal log entry on every restart once the command is already correct.

## [0.28.6] - 2026-07-17

### Fixed
- **Windows hook and setup output now uses UTF-8**: statusLine bars keep their intended Unicode glyphs when Claude Code reads a pipe, and `--setup` / `--unsetup` no longer fail in legacy cp950 consoles when localized messages contain characters such as ✓.
- **Windows panel controls now fit and follow the macOS grouping**: Change Panel and Hide Sections expand in place inside a scrollable menu instead of opening clipped side submenus; the panel menu now ends with only Refresh Now, avoiding duplicate update, position-reset, and quit actions.
- **Windows quota-card empty areas now drag the panel rather than reorder cards**: the Windows shim temporarily marks only non-interactive card presses as native drag regions, retaining saved card order while buttons and links remain clickable.

### Added
- **Windows panel switch buttons now open a focused controls menu**: clicking a panel's built-in Switch Panel button opens a localized HTML overlay for panel, visibility, refresh, notification, and workflow controls; tray-only update, position-reset, and quit actions stay out of the panel menu.
- **Windows tray panels can now be repositioned**: a subtle top drag handle and quota-card empty areas move frameless panels with grab/grabbing cursors; the position is restored on the next open, clamped to the current work area, and can be reset from the tray menu.
- **Windows tray menu parity for daily updates and workflow controls**: the Windows system tray now links to AI Update Daily, offers a Hide Sections submenu for Claude, Codex, and Antigravity, supports quota-alert notifications at the same thresholds as macOS, and exposes Resume Last Session and Token Saver toggles. Changes to visible sections are injected into an open panel immediately; quota alerts use native Windows tray notifications. The macOS-only AI Talent Market remains unavailable on Windows.

## [0.28.5] - 2026-07-16

### Fixed
- **The Claude quota card now explains why it shows no data for desktop-app/headless-only users**: the quota card depends entirely on the statusLine hook, which Claude Code only invokes when rendering an interactive terminal. Users whose usage happens exclusively through the desktop app or other non-TUI surfaces never trigger it, so the card stayed on a generic "status file not found" message even while the hook was correctly installed and Claude Code transcripts kept growing. The card now distinguishes this case — hook installed, transcripts actively updating, status file still missing — and shows a targeted hint that a terminal session needs to run once to sync, instead of the setup-focused message meant for users who never installed the hook at all.

## [0.28.4] - 2026-07-16

### Fixed
- **Windows panel card order now follows across themes**: reloading a theme after dragging a quota card now rereads the shared saved order before state injection, so every draggable panel opens with the same Claude, Codex, and Antigravity card order.
- **The tray panel no longer appears as an empty white/dark rectangle at launch**: pywebview's `resize()` and `move()` call `SetWindowPos` with `SWP_SHOWWINDOW`, and the tray placed its still-hidden window as soon as the panel document loaded — dragging the unrendered panel onto the screen on every start. The window is now placed right before it is shown; after a visible panel switch the placement is re-applied as before.
- **Launching the Windows tray twice no longer leaves a blank white window**: a second instance fought the first over the shared WebView2 user-data directory, so its panel failed to initialize and lingered on screen as a bare white rectangle. The tray now holds a named mutex for its lifetime; a second launch shows an "already running" notice (localized) and exits instead.
- **The status line no longer drops quota data when two Claude Code instances refresh at once on Windows**: the hook's file lock was blocking on POSIX (`fcntl.flock(LOCK_EX)`) but non-blocking on Windows (`msvcrt.locking(LK_NBLCK)`), and a contended lock raised `OSError` that was swallowed — leaving the `rate_limits` carry-forward read-modify-write in `save()` completely unsynchronized. Windows now polls the lock until it is acquired (10s deadline), matching POSIX semantics; genuinely unsupported locking still falls back to the atomic write alone. Measured over 200 concurrent hook pairs: `rate_limits` were lost 21 times before, 0 times after.
- **The Claude Code hook no longer crashes on macOS**: a constant introduced by the Windows lock fix above referenced `errno.EDEADLOCK`, which doesn't exist on macOS — importing `usage_statusline.py` failed immediately for every macOS user. Now falls back to `errno.EDEADLK` when `EDEADLOCK` isn't defined.

## [0.28.3] - 2026-07-16

### Fixed
- **Antigravity quota probing now reads the current Windows CLI OAuth credential**: when the legacy token file is missing or unusable, usage falls back read-only to the `gemini:antigravity` Windows Credential Manager entry. The quota request's user agent now also identifies the actual host platform instead of always claiming Darwin/arm64.
- **Claude Code quota collection now works with Git Bash on Windows**: status-line commands were written with Windows backslashes, but Claude Code runs them through Git Bash when it is installed, where those backslashes escape the path and prevent the Python hook from launching. New commands use portable forward slashes; startup self-heal migrates existing agentdeck-owned commands, and `--doctor` identifies the legacy form and the recovery step.

## [0.28.2] - 2026-07-15

### Fixed
- **Switching panels on Windows no longer risks a blank white window**: the panel-switch action reloaded the document synchronously from inside the pywebview JS-API callback, which could destroy the in-flight JavaScript Promise callback for that call and leave Edge WebView blank. The reload is now deferred until the bridge call has returned to JavaScript, with a pending-switch guard so rapid double-clicks recompute the target panel instead of reusing a stale one. The Windows PyInstaller bundle also now includes the status-line and session-hook source files that the setup and self-heal paths copy at runtime, which it previously omitted.
- **The Windows tray window no longer flashes white regardless of theme**: pywebview's window background defaults to white, which bled through the frameless window's rounded corners (and any unpainted first frame) even when the active panel's CSS was rendering its dark variant. The window background now reads the system's light/dark theme setting and matches the panel's background color.

## [0.28.1] - 2026-07-15

### Added
- **Windows auto-detects the interface language**: with no `AGENTDECK_LANG`/`TT_LANG`/`LANG` set, language detection only knew how to ask macOS (`NSLocale`) and always fell back to English on Windows. It now maps `GetUserDefaultUILanguage()` through `locale.windows_locale`, so a zh-TW / zh-CN / ja / ko Windows UI gets the matching interface out of the box. Environment variables still take precedence.

### Changed
- **mypy now runs on the Windows CI job too**: the `check-windows` job previously skipped type checking, which is how several Windows-only defects (including the tray-startup crash surface) went unnoticed. The platform-conditional code paths (`termios`/`msvcrt` key readers, `os.getuid`, `time.tzset`, pywebview's `Window | None`) are now typed so that `mypy .` is clean on both macOS and Windows.

### Fixed
- **The Windows tray now actually starts**: importing the tray pulled in the `panels` package, whose `__init__` eagerly imported the PyObjC-backed `panels.web_panel`; on Windows this raised `ModuleNotFoundError: No module named 'objc'`, and because the TUI fallback in `main.py` only recognized a missing `wintray` module, the windowed build exited silently with nothing on screen. The panel registry now imports `web_panel` lazily inside `all_panels()` (macOS behavior unchanged), and the fallback degrades to the TUI whenever any module in the tray's import chain is missing, printing the missing module's name.
- **The tray menu and JS bridge no longer break at startup**: pystray rejects menu actions whose lambda carries an extra defaulted positional parameter, so building the panel-switch submenu raised `ValueError` before the icon ever appeared; and pywebview serializes every public attribute of the `js_api` object into the JS bridge, so exposing the tray controller on it recursed through the WinForms window graph until the recursion limit. The panel-id binding is now keyword-only, and the bridge holds the controller in a private attribute.
- **Project names derive correctly from POSIX-style cwds on Windows**: `usage_session_resume._project_from_cwd` and `adapters.claude.project_from_cwd` split paths on `os.sep` only, so a transcript cwd recorded with forward slashes (or a `C:/...`-style path) kept the whole path as the "project" on Windows. Both now normalize separators on Windows before splitting; POSIX behavior is unchanged, since backslashes are legal in POSIX filenames.
- **The test suite collects and passes on Windows**: the `check-windows` CI job had been red since it was introduced. Five test modules that import PyObjC-backed code at module level are now skipped outside macOS via `collect_ignore`; timezone pinning that relied on `TZ` + `time.tzset()` (unavailable on Windows) now pins the conversion points directly; setup-hook tests no longer hardcode `/usr/bin/python3` or `/bin/sh`; and the Codex adapter/consistency tests now sandbox `ARCHIVED_SESSIONS_DIR` and the JSONL disk cache, which previously leaked real `~/.codex` history on any machine with usage data — regardless of OS.
- **Encoded project-path decoding now works on Windows**: `project_from_encoded_path` reconstructed a project's real directory from its dash-encoded name by searching from the filesystem root, but a bare Windows `\` has no drive letter and never matches a real path, so decoding always fell back to the raw encoded string. It now anchors at the drive root (e.g. `C:\`) when the encoded name starts with one; POSIX behavior is unchanged.

## [0.28.0] - 2026-07-15

### Added
- **Full Windows support**: `usage` now runs natively on Windows, including the TUI, Claude Code status-line hook, and Codex history parsing.
- **Windows system tray UI**: a dynamic tray icon shows the Claude quota percentage; its tooltip summarizes Claude and Codex windows. Left-click opens the same 11 HTML theme panels used on macOS through WebView2, while the right-click menu offers panel switching, refresh, launch at login, update checks, and quit.
- **Portable Windows release**: GitHub Releases now include `usage-windows.zip`, containing `usage.exe` for unzip-and-run use. It requires the Microsoft Edge WebView2 Runtime, which is normally already present on Windows 10 and 11.

### Changed
- Windows packaging and CI now use PyInstaller and `windows-latest` for both checks and release artifacts. The optional `windows` extra installs pystray, pywebview, and Pillow; macOS-only PyObjC dependencies are guarded by a Darwin platform marker.
- Status-line hook file locking and generated hook-command quoting are platform-aware, so they work on Windows as well as macOS.

## [0.27.4] - 2026-07-15

### Fixed
- **Codex card no longer leaves a blank gap (and clips the projects list) on four panels**: the "Cloud Observation", "Aquarium", "Prism Arcade", and "Black Hole" panels pinned every quota card at a fixed two-row height. When Codex reports weekly-only rate limits, the session row correctly hides but these four panels kept the card at its full height while the popover window itself had already shrunk by one row, leaving a blank band inside the Codex card and cutting off the projects card at the bottom. The card now collapses along with the missing row, matching the other five panels; the two-row layout is unchanged when both rows are present.

## [0.27.3] - 2026-07-15

### Changed
- **Report generation is much faster, especially on repeat clicks**: generating the "Today"/"Last 7 days" HTML report used to re-open and re-parse every Antigravity conversation database and re-scan Codex's OTel trace log from scratch every time, and recomputed the same entry's local date and working-directory-to-project-name mapping repeatedly within a single report build. All three now cache appropriately (file-level caching for the SQLite sources, in-memory caching scoped to each report build), so a repeat click of the same period is dramatically faster with no change in the numbers shown.

## [0.27.2] - 2026-07-15

### Fixed
- **Opening the popover no longer stutters**: clicking the menu bar icon used to kick off a data refresh whose UI apply raced the popover's first frame on the main thread, and every open re-injected the full state JSON into the panel even when nothing changed. The refresh now starts only after the popover is fully shown, and state injection is skipped when the payload is identical to the last one (still force-reinjected after a WebKit process reload, so recovery is unaffected).

## [0.27.1] - 2026-07-14

### Fixed
- **Antigravity card no longer misreads as maxed out**: the card used to show whichever of the two quota groups (Gemini, or Claude/GPT) was most depleted, so an exhausted Claude/GPT five-hour window read as "100% used" even while the Gemini group the account actually runs on still had plenty left. The card now always tracks the Gemini group (falling back to the most-depleted group only if Gemini is ever absent from the API response).

## [0.27.0] - 2026-07-13

### Added
- **AI Update Daily** — clicking this menu item opens the public [web page](https://aqua5230.github.io/ai-updates/) in your default browser. The page auto-updates every day, covers Claude Code, Codex, and Antigravity, and keeps the full update history; reviewed updates show a plain-language summary in all five UI languages, while unreviewed ones show the official source text.

### Changed
- **HTML report's "AI Tool Update Digest" section removed** — the digest has graduated into its own dedicated web page, so the HTML deep report no longer duplicates it.

## [0.26.1] - 2026-07-13

### Fixed
- **Codex card no longer shows an untitled "--" row**: mid-day on 2026-07-13, OpenAI's server-side rate-limit payload switched to weekly-only (the 5-hour window vanished with the CLI version unchanged), and the loader — which mapped fields by position — shoved the weekly number into the session slot, leaving a blank row behind. Rate-limit windows are now classified by their duration, a window the server no longer reports is hidden entirely (the card shrinks by one row), and the menu-bar Codex percentage falls back to the weekly value while the 5-hour limit is absent. If OpenAI brings the 5-hour window back, both rows return automatically.
- **Antigravity reset countdowns tick down live** instead of freezing at the last-fetched value until the next refresh.

### Changed
- **Antigravity quota now comes straight from the official quota API**: usage reads the sign-in token the Antigravity CLI already stores on your machine (strictly read-only — the file is never modified) and queries the official quota endpoint directly, replacing the background `/quota` CLI probe. Numbers refresh every ~5 minutes instead of 15, countdowns are exact, no helper process is spawned, and the call reads quota metadata only — it never consumes your model quota. Any fetch failure still falls back to the cached snapshot with the usual stale badge. The data-source description in all five README languages is updated to match.
- **Less idle disk I/O**: the JSONL scan caches are flushed to disk at most once per 5 minutes (with a final flush on quit), rapid file-event bursts coalesce into a single refresh, and the four per-project ranking windows are aggregated in one pass over history.
- Antigravity token rows in the HTML report are labeled "Antigravity" instead of "unknown".

## [0.26.0] - 2026-07-13

### Added
- **Antigravity (Gemini) support** — usage now watches a third AI tool alongside Claude Code and Codex:
  - **Quota card in every panel**: session + weekly limits appear as a third card in the classic panel and all nine themed quota panels, each styled in its host theme's visual language, with the same stale-data badge and hide toggle as the other two tools.
  - **Official numbers, no API poking**: quota is read by periodically running the Antigravity CLI's own `/quota` command in the background (15-minute cache) — identical to typing it yourself. No OAuth-token scraping, no internal API calls.
  - **Menu bar segment**: the Antigravity mark and session percentage join the menu bar, complete with a **lion spirit companion** whose animation speed follows Antigravity's own token burn rate — the phoenix (Claude) and dragon (Codex) finally have a third packmate.
  - **HTML report integration**: Antigravity token usage from local logs feeds the deep report.
- **Drag to reorder quota cards**: press and drag the Claude / Codex / Antigravity cards in any panel to swap their order. The arrangement is validated, persisted, shared across all themes, and survives restarts.

### Fixed
- **Antigravity quota probe hardening**: the probe no longer hangs on Antigravity CLI 1.1.1's new workspace-trust prompt, and the stale-data tooltip now describes the probe behavior accurately.
- Fuzz harness imports are static so PyInstaller bundles the parser modules (CI fuzzing only; no user-facing impact).

### Changed
- README now ships in five languages (English, Traditional Chinese, Simplified Chinese, Japanese, Korean) with a cleaned-up presentation.
- AI Tool Update Digest refreshed (Claude Code 2.1.206 / Codex 0.144.1 / Antigravity 1.1.1).

## [0.25.4] - 2026-07-11

### Changed
- **AI Talent Market: full role-library refresh** — all 69 role prompts are restructured (XML-tagged sections, explicit tool guidance, contrastive good/bad examples) for noticeably more reliable in-conversation behavior, across the now 22 packs / 69 roles. The library ships inside the .app bundle, so this update is the way to get it.
- **The menu bar polls less when you're not looking**: the fallback refresh timer stretches from 60s to 300s while the popover is closed, and snaps back (with an immediate refresh) the moment it opens. File-change-driven updates are untouched, so the pinned numbers stay just as live — this only cuts idle CPU wakeups.
- **HTML report density polish**: tighter stat tiles, table rows, and trend rows.

## [0.25.3] - 2026-07-10

### Added
- **Token Saver now holds up in long conversations**: enabling it also installs a per-message reminder hook (`usage_terse_reminder.py`, UserPromptSubmit) that re-injects a one-line terse nudge with every message you send. In an A/B test on real Claude sessions the start-of-session instruction alone drifted badly — late-conversation replies grew +84% (603 → 1108 chars) — while the tail reminder held them steady (538 → 674), keeping late replies ~40% shorter. Existing installs pick the new hook up automatically via self-heal. Claude Code only (Codex CLI has no UserPromptSubmit equivalent).

### Changed
- **"Terse Mode" is renamed "Token Saver"** in the menu across all five languages — the name now states the benefit instead of the mechanism.
- **Spirit critters are now always on**: the phoenix/dragon animation lives permanently beside the percentages; the "Summon Spirits / Dismiss Spirits" toggle is gone.

## [0.25.2] - 2026-07-10

### Fixed
- **Phoenix menu-bar animation was nearly static in 0.25.1**: that release accidentally replaced all 5 menu-bar animation frames with near-identical high-res art meant only for the Year Wrapped report card, so the animation barely changed between frames. The menu-bar frames are restored to the original animated set, and the Wrapped report card now reads from its own dedicated `wrapped.png` asset per critter so the two no longer share a file.

## [0.25.1] - 2026-07-10

### Changed
- **Sharper phoenix critter sprites**: the Claude-side menu-bar critter animation now ships 216×216 source art (up from 54×54) for crisper rendering on Retina displays; the template-image alpha masking is unchanged.

## [0.25.0] - 2026-07-10

### Added
- **Save the report as a .png image**: the share dialog gains a third button next to .html/.csv. It renders the report with a vendored html-to-image v1.11.13 (MIT) — fully offline, no network, and it honors the "hide project names" toggle so a masked screenshot is one click.

### Changed
- **Report visual redesign (warm glassmorphism)**: warm ink background with amber/jade glows, frosted-glass cards over a subtle noise texture, and a gold/jade/coral accent palette replacing the old blue/purple. The contribution heatmap turns gold, the base type scale grows to 17.5px with a clearer size hierarchy, and headings/body adopt Grenette/Styrene font stacks (system-font fallbacks; no font files embedded or fetched).
- **Share dialog copy is audience-neutral**: the "Send to a colleague / manager" heading is now "Share a copy" across all five locales.

### Security
- CI hardening while closing out this cycle's supply-chain checklist: ClusterFuzzLite + Atheris fuzzing for the JSONL parsers (base image pinned by digest), CodeQL actions bumped to v4, and routine action bumps (setup-python 6.3.0, setup-uv 8.3.2) — all dependabot PRs merged and both OpenSSF Scorecard alerts triaged.

## [0.24.11] - 2026-07-08

### Fixed
- **AI Tool Update Digest went blank after upgrading from 0.24.9 or earlier**: the new versions-array schema introduced in 0.24.10 caused `_normalize_payload` to return an empty list (not `None`) when reading a pre-0.24.10 cache file, which `load_ai_updates` then treated as a valid "fresh" empty result instead of refetching from GitHub — hiding the section for up to 24h (the cache TTL) on every machine that had used an older version. Legacy-schema caches now correctly trigger a refetch.

## [0.24.10] - 2026-07-08

### Added
- **AI Tool Update Digest now keeps history**: previously each refresh of `ai_updates.json` overwrote the prior period, so older updates were lost. The digest now stores every tool's updates as a versions array (newest first) and the report adds a "View update history" collapsible section beneath each card so older periods stay browsable.

### Changed
- **AI Tool Update Digest content refreshed**: Claude Code 2.1.202, Codex 0.143.0-alpha.38, Antigravity 1.0.16 (covering 2026-07-01~07-08).

## [0.24.9] - 2026-07-08

### Fixed
- **Analysis report occasionally failed with `ZipImportError: bad local file header`**: `analyzer/reporter.py` imported three single-file modules (`persona_loader.py`, `subscription.py`, `ai_updates_loader.py`) that lived outside the package directories py2app already unzips, so they still loaded through `python313.zip` — the same failure mode the earlier adapters/analyzer/ui packaging fix was meant to close. Moved all three under `analyzer/` so the entire report pipeline is now free of zipimport.

## [0.24.8] - 2026-07-07

### Changed
- **AI Talent Market catalog expanded**: the bundled `instate-cli` was rebuilt from upstream to add 3 new roles — Technical Writer and UX Researcher (extending the solo-software-studio and solo-product-consultant packs to 4 roles each) and AI Visual Production (extending the content-creator pack to 4 roles) — plus a rename of every role's persona name to a real singer's given name across all five locales for easier recall. No usage code changed; this is a vendored-content refresh.

## [0.24.7] - 2026-07-07

### Fixed
- **Black hole panel: the black hole was barely visible behind the cards**: card surface opacity (0.28 → 0.14) and backdrop blur (4px → 1.5px) were heavy enough to bury the accretion disk and event horizon drawn on the background canvas. Both were lowered so the black hole stays clearly visible through the cards.
- **Midnight aquarium panel: fish and jellyfish were hidden behind the cards**: same treatment as the black hole panel — card surface opacity (0.22/0.28 → 0.13/0.17) and backdrop blur (12px → 2.5px) lowered so the aquarium life stays visible while text remains readable.

### Docs
- **README overhauled in both languages**: restructured along conventions surveyed from well-maintained open-source developer tools, with a complete inventory of current features.

## [0.24.6] - 2026-07-07

### Changed
- **AI Talent Market code-reviewer role strengthened**: the bundled `instate-cli` was rebuilt from upstream — the code-reviewer role now carries a security/boundary-condition checklist and flags over-engineering, folded into the existing persona rather than added as overlapping new roles. No usage code changed; this is a vendored-content refresh.

## [0.24.5] - 2026-07-06

### Changed
- **AI Talent Market catalog expanded**: the bundled `instate-cli` was rebuilt from upstream to add 4 new role packs (12 new roles) — content creator, event planner, translation/localization, and personal finance advisor. No usage code changed; this is a vendored-content refresh.

## [0.24.4] - 2026-07-05

### Changed
- **AI Talent Market catalog expanded**: the bundled `instate-cli` was rebuilt from upstream to add 11 new role packs (33 new roles) — customer support, virtual assistant, ecommerce operator, career coach, data analyst consultant, sales, game studio, HR recruiting, project management, paid media, and product consulting — plus a guardrail line each on the contract-review, tax-filing-prep, and design-proposal-quote roles covering unauthorized-practice and IP-assignment risk. No usage code changed; this is a vendored-content refresh.

## [0.24.3] - 2026-07-05

### Fixed
- **AI Talent Market panel always showed pack/role names in Chinese**: `talent_market_bridge.list_state()` called the bundled `instate-cli` without a language argument, so it always fell back to its default locale even though the CLI now supports five-language translations (`zh-TW`/`zh-CN`/`en`/`ja`/`ko`) for pack and role names. usage's already-detected UI language is now passed through, so the panel matches the rest of the app instead of being locked to Chinese.

## [0.24.2] - 2026-07-05

### Fixed
- **Session-resume handoff could surface skill-expansion noise and duplicate the same request**: `usage_session_resume.py`'s `_parse_session` collected every `type: "user"` transcript entry as a candidate "recently working on" request without checking Claude Code's `isMeta` flag, so skill/command expansions injected into the transcript (e.g. a full `SKILL.md` body) could show up as if they were a real request. Dedup also only compared against the immediately preceding request, so the same request separated by one of these injected entries counted twice, wasting handoff slots that are capped at 3. `isMeta: true` entries are now skipped, and dedup checks against every request seen so far, not just the last one. (Reported in #46 by @apple8409.)

## [0.24.1] - 2026-07-05

### Fixed
- **Menu bar could peg a full CPU core after launch on machines with unpriced models in their history**: `pricing.py`'s model-to-price lookup ran a full linear scan of the entire LiteLLM pricing table for every history entry whose model wasn't in it, with no caching of the "not found" result — so every refresh re-scanned the same unresolvable models (e.g. sessions logged by a non-Anthropic/OpenAI backend) from scratch, thousands of times per refresh on machines with a lot of that history. The lookup is now memoized per pricing-table generation, so a given unresolvable model is only scanned once.
- **Claude Code history reparsed from scratch on every relaunch**: `history_loader.py`'s per-file JSONL parse cache only lived in memory, unlike the matching Codex-side cache added in 0.24.0, so every app restart — including auto-launch at login — paid the full history reparse again (measured 5+ seconds on a long-lived install). It now persists to disk the same way the Codex loader already does.

## [0.24.0] - 2026-07-05

### Added
- **AI Talent Market**: a new menu-bar panel for installing curated teams of Claude Code subagent personas — organized by scenario (a one-person law practice, a solo software studio, and more) — straight into `~/.claude/agents/`; once installed, call a persona by name in any Claude Code conversation. Search or browse by team, drill into a role for a full write-up and one-click launch into a new Terminal session, and pick which folder each launch targets instead of it being guessed for you. Runs fully local through a bundled companion CLI — no account, no network call.

### Fixed
- **Menu bar refresh could take 17+ seconds on long-running installs**: the Claude Code / Codex history loaders cached parsed JSONL files behind a 512-entry LRU, too small once a machine has accumulated more sessions than that — every refresh evicted and fully re-parsed files that had just been cached the tick before. Both loaders now parse incrementally from the last confirmed byte offset instead of re-reading whole files, the cache is sized to hold a real working set, and a redundant title update that forced a full relayout on every critter-animation frame has been removed too.

## [0.23.2] - 2026-07-04

### Fixed
- **Matrix panel's countdown and footer text was too dim to read**: `--muted` opacity was bumped up and a subtle glow (matching the card titles) added to the reset countdown and footer status lines.
- **Black Hole panel's signature animation was barely visible**: the accretion-disk scene was drawn directly behind the cards, and their 16px frosted-glass blur was smearing it into a faint blob; the blur is now much lighter so the disk, event horizon, and particle stream actually show through.
- **Newspaper and Win95 panels could clip the last project row**: both panels' outer layout was missing the `flex: none` / `flex: 1` split every other panel uses to absorb variable content height, so with 3 projects showing, the bottom of the list (and sometimes the footer) got silently cut off by `overflow: hidden`. Layout fixed and registered panel heights recalibrated to the real measured minimum for each panel (Win95 800→870, others tightened after also trimming row spacing).
- **Newspaper panel's row spacing was looser than every other panel**: track height, line-heights, and card padding are now in line with Classic's proportions, so the panel isn't noticeably taller without needing extra clipping-avoidance padding.

### Changed
- **Newspaper panel now leans into the "aged paper" look**: deeper amber tone, a faint compass-rose watermark, ink-shadowed titles, and a double-line decorative border.

### Added
- **Terse Mode now covers Codex CLI too**: the same menu-bar toggle installs a matching SessionStart hook for Codex when it's detected on the machine, using Codex's native hooks system (`[features] hooks = true` plus a `~/.codex/hooks.json` entry). No separate switch — one toggle, both tools. Turning it off only removes usage's own hook entry; it leaves the `hooks` feature flag and any other hooks you've installed for Codex untouched.

## [0.23.0] - 2026-07-04

### Added
- **Terse Mode**: a new menu-bar toggle that asks Claude Code to answer more tersely for the whole session — cutting hedging, filler, and repeated preamble while keeping code, commands, file paths, and error messages byte-exact. Fully local (just a SessionStart hook, no API calls), off by default, and announces itself at the start of your first reply — merged into the Progress Concierge's greeting when both are on, or on its own line otherwise. Like any style instruction, it's a request rather than a hard constraint: on a very long conversation it can gradually fade and drift back to Claude's normal verbosity, at which point a one-line reminder brings it back.

## [0.22.14] - 2026-07-03

### Fixed
- **Archived Codex sessions could show stale data**: usage counted `~/.codex/archived_sessions/` when computing totals but didn't watch it for changes, so edits there might not refresh the menu bar until an unrelated refresh happened; the archived folder is now included in the same change-detection that drives live updates.
- **A broken agentdeck-data hook no longer causes constant background rescanning**: when Claude Code's status hook goes stale, usage now caches the "is there recent activity" check briefly instead of rescanning your entire `~/.claude/projects` tree on every poll.

### Added
- **A small warning badge appears if local usage history can't be read**: previously, a failed read silently fell back to the last known data with no visible sign anything was wrong; the Project Usage card now shows a brief note (hover for detail) so you can tell "no new data" apart from "something broke."

### Performance
- **Faster per-refresh history scans**: each refresh previously walked the Claude/Codex session directories multiple times (once to detect changes, again per data source); it's now scanned once and reused.

## [0.22.13] - 2026-07-02

### Added
- **HTML report gets an "Avg per Message" KPI card**: a sixth summary card shows total tokens divided by message count, giving a quick read on how much each message burns (this includes cache tokens, so it reflects burn per message rather than literal message length).

## [0.22.12] - 2026-07-01

### Fixed
- **New model pricing refreshes as soon as usage sees an unknown model**: fresh cached pricing could hide newly-added models until the 7-day TTL expired, temporarily rendering them as $0.00/unknown. A pricing miss now triggers a debounced background refresh, and Claude Sonnet 5 has an offline fallback price so first-run or offline usage still estimates cost.

## [0.22.11] - 2026-06-27

### Fixed
- **Usage charts group days by your local time, not UTC**: the daily/weekly/monthly aggregates bucketed each entry by its UTC calendar day, so usage in the local pre-dawn hours (e.g. 00:00–08:00 at UTC+8) was credited to the previous day; timestamps are now converted to local time before bucketing, matching the HTML report.
- **Archived Codex sessions are no longer undercounted**: usage now scans `~/.codex/archived_sessions/` alongside `~/.codex/sessions/`, so Codex sessions that have been archived still count toward your totals (no change when that directory doesn't exist).

## [0.22.10] - 2026-06-24

### Added
- **The AI tool updates bulletin now ships in five languages**: each bulletin item previously carried only Traditional Chinese and English, so Simplified Chinese, Japanese, and Korean readers fell back to English; every item now includes zh-CN/ja/ko translations that keep each technical term's plain-language gloss and everyday metaphor in the reader's own language. The bulletin content was also refreshed to Claude Code 2.1.187, Codex 0.142.0, and Antigravity 1.0.11.

## [0.22.9] - 2026-06-24

### Added
- **World Cup panel: each team's squad size now reflects its usage**: a side using more of its session quota fields more players (5–8) and presses its formation toward midfield, sharing the same session-percent signal that already drives the ball drift.

### Fixed
- **Models with no pricing data show "—" instead of a misleading $0.00**: the cost column rendered unknown models as $0.00, which reads as free rather than unknown; unavailable costs now render as "—" in both the HTML report and the CSV export.
- **Codex quota rows are labelled by window length**: the free-plan 30-day window no longer shows as "Session" — each row's label now comes from the window length Codex reports (≈ Session / Weekly / Monthly).
- **World Cup quota bars now fill their whole half**: the duel bars used auto-margins that bunched both fills against the centre line, leaving the outer ends blank so a 100% side never reached the track edge; each fill is now anchored to the centre and extended outward.

### Performance
- **Faster Codex log parsing**: unchanged session files are no longer re-read on every poll, and a versioned on-disk cache lets a fresh launch reuse prior parse results instead of re-scanning all history cold.

## [0.22.8] - 2026-06-23

### Fixed
- **A panel that fails to load is no longer pinned to its error screen until restart**: the panel caching added in 0.22.7 stored whatever `build_view` returned — including the `ErrorPanelView` fallback shown when a panel's HTML can't be read — so once a load failed, switching back kept showing the error even after the file was available again. usage now caches only successfully-built web views; a failed build is shown but left uncached and rebuilt on the next switch, so a transient read failure recovers on its own.

## [0.22.7] - 2026-06-23

### Fixed
- **Switching panels no longer flickers**: every switch tore down the WKWebView and reloaded its HTML, exposing the dark backing layer until the load finished — a visible flicker, plus the popover closed and reopened. usage now caches each panel's web view (lazily, capped at 6 with LRU eviction) inside a container view and switches by toggling visibility and re-injecting the latest state, so a previously-opened panel reappears instantly with no reload. The first build of a panel fades in from a same-color overlay that is removed on the first successful paint (or after a 1.5s safety timeout). The popover no longer closes and reopens on switch.

## [0.22.6] - 2026-06-23

### Fixed
- **Annual Wrapped and the 52-week contribution heatmap no longer lose history when source logs are pruned**: the year view recomputed everything from whatever Claude Code / Codex session logs still existed on disk, so once those logs were rotated away it could only ever show the last ~2 months. usage now persists a daily ledger (`~/.agentdeck/year_ledger.json`) that accumulates over time — each rebuild merges the currently-available days in (overwriting a stored day only when the fresh total is at least as large, so a partially-pruned day can't shrink the record) and trims entries beyond the 53-week window. The heatmap, streaks, active days, and Wrapped totals are all computed from the merged ledger, so coverage fills toward a full year from here on.

## [0.22.5] - 2026-06-22

### Fixed
- **Panel no longer goes permanently blank after a context-menu "Reload"**: the popover panel loads its HTML via `loadHTMLString` with no base URL, so the WKWebView system context-menu Reload reloaded `about:blank` and left the panel blank with no obvious way to recover (#42). usage now strips navigation items (Reload/back/forward/open/download) from the panel's context menu, and internal reloads re-inject the original HTML instead of calling `reload()` — which also fixes panel recovery after the web-content process is terminated.

## [0.22.4] - 2026-06-22

### Fixed
- **Analysis report no longer crashes with "bad local file header" inside the packaged .app**: the report modules (`analyzer`/`adapters`/`ui`) were compiled into the bundle's `python313.zip` and loaded lazily via `zipimport`, so a single corrupt zip entry surfaced as a `ZipImportError` the moment a report was generated. They are now unzipped into the bundle as real directories (py2app `packages`), bypassing `zipimport` entirely. The bundle's `python313.zip` also no longer ships CPython's test suite, pytest, or setuptools, shrinking it from 1665 to 819 entries and cutting the surface for a corrupt entry. This deepens the packaged-report fix from 0.22.2.

## [0.22.3] - 2026-06-22

### Added
- **Warns when the status line stops updating while you're still working**: the menu bar percentage comes only from the file the status line hook writes, so if that hook gets unwired (another tool rewrites `settings.json`) or stops firing, the pinned number would silently freeze. usage now detects this — when the status file hasn't updated for 30 minutes but your `~/.claude/projects` logs show recent activity — and shows an actionable warning telling you to re-run `--setup` or restart Claude Code. The last known percentage is kept, never fabricated, and there is still no network call.

## [0.22.2] - 2026-06-21

### Fixed
- **HTML report no longer fails inside the packaged .app**: the year-in-review spirit images (phoenix/dragon) were resolved with a source-tree path that doesn't exist in the py2app bundle, so generating any report raised `FileNotFoundError`. They are now resolved through the bundle's resource path, with the source-tree path kept as a fallback for source/CLI runs.

## [0.22.1] - 2026-06-21

### Fixed
- **Idle menu-bar refreshes no longer react to unrelated agent state writes**: FSEvents now watches Claude and Codex usage-history directories instead of their entire data roots, and unchanged status titles no longer trigger redundant AppKit layout work.

## [0.22.0] - 2026-06-21

### Added
- **Year in review in the HTML report**: two new sections that turn a year of local usage into one glance. A GitHub-style 52-week contribution heatmap shades each day by how many tokens you burned, with your current and longest active streaks and your busiest day called out beside it. A "Wrapped" card sums up the year — total tokens, cost, active days, longest streak, and your most-used model and project — and crowns you with the spirit you leaned on most: a phoenix if you ran more Claude, a dragon if you ran more Codex. All computed from local files, no network.
- **Reports stay fast on huge histories**: the year of data behind those sections is cached to disk and served instantly on repeat opens, only recomputed once it goes stale — so the report opens quickly even when your logs are enormous.

## [0.21.1] - 2026-06-20

### Added
- **AI Tool Update Digest in the HTML report**: a new section that sums up recent updates to the AI coding tools you use — Claude Code, Codex, and Antigravity — rewritten in plain, layperson-friendly language as one-idea cards, each keeping the official changelog verbatim underneath. The content is fetched from a small JSON file on GitHub, so it stays current without an app update and makes no other network calls.

## [0.21.0] - 2026-06-20

### Added
- **Summon Spirits — an animated companion in your menu bar**: a new "Summon Spirits" menu item toggles a small white silhouette that runs next to your usage percentages — a phoenix for Claude, a dragon for Codex. It animates faster the harder you burn tokens (idle -> paused, heavy -> sprinting), driven entirely by your local burn rate. Off by default; the on/off state is remembered. No network, like everything else.
- **`usage export` command**: dump your usage totals to CSV straight from the terminal.
- **CSV download in the HTML report**: the report's share dialog can now export the project/model breakdown as a CSV file (replacing the old copy-file-path action).

## [0.20.3] - 2026-06-18

### Fixed
- **Forked Codex conversations no longer replay parent history as new usage**: Codex can embed a timestamp-rewritten copy of the parent conversation in a fork JSONL. The loader now matches and excludes that replay while retaining both the original parent usage and new post-fork usage. (#40, by @ericweichun)
- **Codex reasoning tokens are no longer charged twice**: `reasoning_output_tokens` is already included in Codex's `output_tokens`, so JSONL and SQLite usage readers now price the output total once. (#40, by @ericweichun)

## [0.20.2] - 2026-06-16

### Fixed
- **Codex model attribution now falls back to turn context**: newer Codex sessions can store the model in `turn_context.payload.model`, while `state_5.sqlite` may not have a matching thread row yet. The reader still prefers SQLite when available, but now uses the turn context as a fallback so cost estimates and model distribution no longer collapse to unknown or $0. (#38, by @ericweichun)
- **Animated quota rows no longer restart on every panel refresh**: panels with animated quota tracks, including Prism Arcade, Black Hole, and Aquarium, now mount each quota row once and update it in place instead of rebuilding the markup on every status update. This prevents the CSS animation flicker during normal refreshes. (#39, by @ericweichun)

## [0.20.1] - 2026-06-14

### Changed
- **Context-window nudge reframed around quality, and fires earlier (≥70%)**: the status line reminder added in 0.20.0 was framed around cost, but Claude Code (and Codex) auto-compact at ~80% and prompt caching makes resent context cheap — so the cost angle added little. What actually degrades as a conversation grows is quality: models lose the middle of long inputs well before the window fills. The nudge now triggers at 70% — ahead of the lossy automatic compaction — and suggests taking control yourself: `/clear` when switching tasks, or `/compact` to keep the focus you choose. The dollar figure was dropped.

## [0.20.0] - 2026-06-13

### Added
- **Status line nudges `/clear` when the context window goes heavy (≥80%)**: once a Claude Code conversation fills its context window past the red zone, the status line appends a one-line reminder. Past that point every turn resends a heavy context — pricier turns and a faster rate-limit burn, both of which `/clear` resets. The nudge shows the context % and, when available, the session cost, in all five languages.

### Fixed
- **Codex 5h quota no longer goes stale on long-lived sessions**: the rate-limit reader scanned Codex session files newest-date-directory first and stopped at a scan limit, which could skip the file that was *actually* modified most recently when a long session keeps appending to an older creation-date directory. It now sorts all visible session files by modification time, so the menu bar always reflects the newest snapshot. (#37, by @ericweichun)

## [0.19.1] - 2026-06-12

### Fixed
- **Hidden Claude Code section no longer leaks a setup error**: Codex-only users who hid the Claude Code section still saw a "status file not found — run `python3 main.py --setup`" message in the popover footer, plus an "Install Hook" button. Both are Claude Code-specific and are now suppressed while the section is hidden; the footer falls back to a neutral synced status. (#36, reported by @ilss0902)

## [0.19.0] - 2026-06-11

### Added
- **Hide Claude Code section**: a new "Hide Sections ▸" submenu in the Switch Panel menu lets you hide Claude Code and Codex independently, so Codex-only users can hide the Claude Code card from every panel theme and the Claude Code percentage from the menu bar (Codex then leads the readout). Every panel keeps its "Switch Panel" button reachable — when the Claude Code card is hidden, the button moves to the next visible card. (#35, requested by @ilss0902)

### Changed
- **Hiding a provider now also hides its percentage from the menu bar** (previously "Hide Codex Section" only hid the popover card). With both providers hidden, the paw icon stays in the menu bar as the click target.
- **Shorter settings menu**: the "Automatically Check for Updates" row is gone — update checks simply stay on by default (still honored if disabled in `~/.claude/agentdeck-preferences.json`), and the two hide toggles are consolidated into the "Hide Sections ▸" submenu.

## [0.18.0] - 2026-06-11

### Added
- **Health-check diagnosis on every new conversation**: usage now runs a background diagnosis engine against your Claude Code session logs and, when it finds meaningful waste, quietly appends a one-line reminder to the Progress Concierge's opening handoff. Say "show me" and the model reads the full snapshot (`~/.claude/agentdeck-diagnosis.json`) and explains findings with specific suggestions. The reminder is suppressed for 7 days once a fingerprint is seen, re-surfaces when the diagnosis changes, and is skipped entirely when the snapshot is stale (>48 h).
- **Five-rule diagnosis engine** (`analyzer/diagnoser.py`): detects repeated file reads, polluter directories (node_modules, .venv, dist, …), anomalous session sizes, noisy Bash output, and repeated Bash commands. Findings are ranked by estimated token waste so the most actionable finding is always surfaced first.
- **Daily diagnosis snapshot** (`usage_diagnosis_snapshot.py`): the menu-bar app refreshes `~/.claude/agentdeck-diagnosis.json` once per day in the background so the cost estimate is always fresh when you open a new conversation.

### Fixed
- **Anomaly-session waste estimates are no longer inflated ~9×**: the engine previously counted the entire token total of an anomalous session as waste and priced every token at the full $3/MTok input rate. Long sessions are dominated by cache reads billed at a tenth of that ($0.30/MTok), and the work done in the session isn't waste at all — only the excess over the project baseline is. Cost is now split by token type and scaled to the excess share (real-data result: $254 → $27).

## [0.17.1] - 2026-06-10

### Fixed
- **Lepidoptera panel no longer shifts when the project list is empty**: the panel was vertically centered, so with no project data the cards floated to the middle of the popover and jumped when projects appeared. It now top-aligns like the other panels, with the project card absorbing the extra height, so the layout stays stable whether or not projects are listed.

## [0.17.0] - 2026-06-10

### Added
- **New "Lepidoptera" panel theme**: a cyanotype blueprint plate inspired by the Fable 5 launch — deep Prussian-blue ground with a cyan engineering grid, the Claude Code and Codex logos mounted in cyan registration frames, monospace engineering readouts, corner crop marks, and white technical line-art butterflies drawn as schematics (construction circles, centerlines, wingspan dimensions) that drift and beat their wings across the panel. Pick it from "Switch Panel". Honors `prefers-reduced-motion`.

## [0.16.3] - 2026-06-10

### Changed
- **Cleaner project list on more panels**: removed the redundant row separators on the Matrix, Newspaper, and Windows 95 panels — each already shows a per-project usage bar, so projects are now divided by that bar alone, matching the default panel. (Panels that rely on separators instead of a usage bar are unchanged.)

## [0.16.2] - 2026-06-10

### Changed
- **Homebrew now ships as a cask**: usage is a GUI app, so it's now distributed via Homebrew's cask format — it drops `usage.app` straight into your Applications folder and skips the formula relocation/re-signing pass, which also fully fixes the earlier `usage.app/usage.app` doubled-path `Errno::ENOENT` install failure. Install with `brew install --cask aqua5230/usage/usage`; if you previously installed via the formula, run `brew uninstall usage` first, then reinstall. (Thanks @anatolii-maslennikov-improvado for reporting #34)
- **Sharper, cleaner default panel**: the default menu-bar panel now renders text with crisper font smoothing and standard font weights, shows project rankings as filled number badges (top project highlighted in green), brightens the active tab, drops the redundant row separators, and fixes the slightly clipped top edge on the project token counts.

## [0.16.1] - 2026-06-07

### Fixed
- **Homebrew install no longer fails**: because the release zip had a single top-level `usage.app` directory, Homebrew would auto-`chdir` into it and then fail to find the file to install, raising `Errno::ENOENT ... usage.app`. The formula's install path is fixed — just reinstall. (Thanks @teddy123434 for reporting #32)
- **Claude Code no longer errors on startup after installing the status-line hook from the .app**: installing from the packaged .app used to write the app's bundled Python — which can't run standalone outside the bundle — into the hook config, so Claude Code threw `Could not find platform independent libraries` on startup and the status line wouldn't show. It now always uses the system `/usr/bin/python3`, and any previously corrupted config is repaired automatically on next launch or re-run of setup. (Thanks @teddy123434 for reporting #32)

## [0.16.0] - 2026-06-07

### Added
- **Progress Concierge now surfaces last session's uncommitted changes**: the automatic "where you left off" handoff on a new conversation also lists the file changes the previous session hadn't committed yet, so you don't have to recall them.
- **EMA-smoothed burn-rate forecast**: the "time until empty" estimate now uses an exponential moving average over recent interval rates instead of a single first-to-last slope, making it more responsive to sudden acceleration and steadier against single-point noise.

### Fixed
- **Packaged .app no longer crashes on a non-terminal launch**: double-clicking the .app or launching it in the background could crash the moment it opened the panel or requested notification permission (`Argument 3 is a block, but no signature available`), because py2app shipped the bare WebKit/UserNotifications modules without their full wrapper metadata. The required block signatures are now registered unconditionally and the wrappers are bundled.
- **Missing quota data no longer triggers a false "quota empty" alert**: when a quota window temporarily has no reading (e.g. an expired Codex 5-hour window), it was treated as depleted — firing a notification with a broken "back after --" body. Depletion now requires an actual 100%.
- **A malformed locale string can no longer crash the UI**: if a translated string's placeholder doesn't match the call site's arguments, the lookup now falls back to English, then to the raw key, instead of raising.

### Changed
- **Shorter burn-rate warning**: removed the "(N× faster than / under average pace)" suffix that pushed the red warning line past the panel width. The warning now shows only time-to-empty and the reset countdown.

### Docs
- **Open-source prep: security policy and license headers**: added a bilingual `SECURITY.md` (vulnerabilities go to a private email, not public Issues), an AGPL-3.0-only header on every Python file, and the maintainer's GitHub handle on the `LICENSE` copyright line.

## [0.15.14] - 2026-06-07

### Fixed
- **Claude Code quota no longer briefly drops to "--" when entering a new folder**: on the first status-line refresh of a new session, the data Claude Code sends may not yet include rate limits; the hook used to overwrite the status file wholesale with this incomplete data, wiping out the previously valid quota and briefly showing "--" plus "send a message to sync your quota" until you sent another message. The hook now preserves the existing complete quota when the incoming data is incomplete.

## [0.15.13] - 2026-06-06

### Fixed
- **Estimated cost now recomputes after a pricing update**: a cost computed with fallback prices was written back and cached onto usage entries, so it was never recomputed once real prices loaded — leaving cost figures persistently off (mainly for entries without a source cost, e.g. Codex). The estimate is no longer written back, so it reflects updated prices immediately.
- **Web panel no longer reloads endlessly when injection keeps failing**: if state injection failed repeatedly the panel would loop reloading; reloads per payload are now capped (WebContent-process crash recovery is unaffected).

## [0.15.12] - 2026-06-06

### Fixed
- **Fixed a file-descriptor leak from Codex SQLite connections not being closed after reads (#30)**: reading Codex's `logs_2.sqlite` / `state_5.sqlite` only ended the transaction without actually closing the connection, accumulating open file descriptors over long runs. Connections are now properly closed after every read.
- **Codex quota refresh is now applied before the history scan (#31)**: during background refresh, the Codex quota result is now applied to the main view synchronously before the project history scan runs, avoiding a brief display of stale quota.

## [0.15.11] - 2026-06-06

### Fixed
- **Web panel now recovers automatically after its render process crashes (#29)**: the WKWebView's web content process can be terminated on its own while the app itself keeps running, leaving the panel blank/grey until the whole app is restarted. The panel now detects content-process termination, reloads, and re-applies the last payload to recover; it also reloads and retries when JavaScript state injection fails.

## [0.15.10] - 2026-06-05

### Added
- **New "Insights" section in the report**: below the usage cards, a few local-rule highlights that the raw cards don't show — period-over-period change, the single heaviest spike day, a notable shift in model/project share, your pace, and one matching suggestion. At most five lines, with no fact repeated. Computed entirely on-device: no network, no API, no reading of conversation content.

## [0.15.9] - 2026-06-05

### Fixed
- **Menu bar / report no longer fail on non-ASCII (e.g. Chinese) project paths**: a .app launched by double-click has no locale set, so resolving project names via `git` decoded its output as ASCII and raised `UnicodeDecodeError` on paths containing Chinese/Japanese/Korean/accented characters. This affected `history_loader`/`codex_loader` (live menu bar) and `persona_loader` (Usage Habits), leaving the report's "Usage Habits" section blank for non-today ranges. `git` output is now always decoded as UTF-8, so paths in any language work.

## [0.15.8] - 2026-06-05

### Fixed
- **Codex "Session (5h)" quota no longer blanks out when the window expires**: after the 5-hour window resets, the session used to show blank (`--`), inconsistent with the Claude side; it now shows 0% like Claude. The CLI and menu bar now read rate limits from the same source, so their numbers no longer disagree.

### Other
- `doctor` now reports Codex diagnostics: latest session-log age, `logs_2.sqlite` rate-limit row count, `state_5.sqlite` status, and whether 5h / weekly quota data is currently available — making "why isn't it detected" easy to diagnose.

## [0.15.7] - 2026-06-04

### Fixed
- **Menu bar no longer blanks out when a refresh fails (#27)**: follow-up to #25. Local project usage / today's stats / the status line are now loaded *before* the remote quota fetch, and preserved when that fetch fails, so the view no longer flashes empty. Alert (NSAlert) creation or icon-setup failures now fall back to a safe no-op instead of interrupting the menu bar update.
- **Project Usage "30d" report aligns with a rolling 30 days (#28)**: generating a report from the menu bar's "30d" Project Usage range previously mapped to "this month" (1st of the month to today), which didn't match the labeled rolling 30-day range. It now maps to the report pipeline's `last30` (the last 30 days).

### Docs
- Landing page theme showcase refreshed, feature icons and hero banner updated, and a panel gallery added to the READMEs.

## [0.15.6] - 2026-06-03

### Changed
- **New cyberpunk-cat app icon**: replaces the teal-paw placeholder with the real usage icon (a cyberpunk-style cat). It ships with the `.app` starting this release, so the new icon shows in the Dock / Finder / menu bar after install.
- **README onboarding improvements**: (1) a top-level Quick Start that lifts the one-line Homebrew install up to where you can copy-paste it without scrolling; (2) a Star History chart at the bottom.

## [0.15.5] - 2026-06-03

### Changed
- **Color Claude / Codex brand icons in the menu bar**: the menu bar previously marked each service's usage with emoji (🐾 for Claude, 📜 for Codex). It now shows the official Claude and Codex brand icons in color, which read more clearly on both light and dark menu bars.

## [0.15.4] - 2026-06-03

### Fixed
- **Panel load failures no longer degrade to a silent grey window**: when the popover's embedded web panel fails to load, it previously fell back to a blank dark window with no explanation. It now shows a native error view with the error detail and a GitHub report link, and logs navigation failures / render timeouts under `AGENTDECK_DEBUG=1` for easier diagnosis.

## [0.15.3] - 2026-06-02

### Fixed
- **Codex quota no longer blanks out on refresh errors (#25)**: follow-up to #24. When the later refresh stage (history parsing) failed, the error state reset the Codex session/weekly rows to blank, overwriting the quota that had already been loaded at the start of the refresh. The error path now preserves those already-loaded Codex rows, so they no longer flash empty.

## [0.15.2] - 2026-06-02

### Fixed
- **Steadier background refresh**: file-change–triggered refreshes are now always marshalled to the main thread, and the refresh routine has an outer guard so it can't get stuck in a state where it never refreshes again.

### Performance
- **Lighter refresh when sessions pile up**: history change-detection narrowed from scanning all of `~/.claude` to the `~/.claude/projects` it actually reads; Codex recent-session enumeration now walks the dated folder structure and scans only what's needed (skipping hidden files like `.DS_Store`) instead of rglob-ing the whole tree on every refresh.
- **No stall on first launch / offline**: the pricing-table download moved to the background; cost calculation always uses the local cache or built-in fallback first and auto-refreshes once the download lands. A long-running app also refreshes pricing in the background after the cache expires.

## [0.15.1] - 2026-06-02

### Fixed
- **Codex quota shows fresher, more accurate numbers (#24)**: (1) the menu-bar Codex quota now updates at the very start of each refresh instead of waiting for the slower history pass; (2) SQLite and JSONL sources are merged per window (5-hour / weekly) instead of picking one whole source, so a just-hit 100% limit is no longer overwritten by an older 80% snapshot; (3) small usage shows a fractional percentage instead of rounding to 0%; (4) the refresh timer uses the configured interval instead of a hard-coded 300s; (5) FSEvents-triggered refreshes queue instead of being dropped while one is in flight; (6) if the Claude Code read fails mid-refresh, the already-loaded Codex percentage is preserved instead of flickering away.
- **Stale "🆕 update available" badge no longer lingers after upgrading**: the cache cleanup previously ran only inside the update-check path, so the badge stuck until the app restarted; it now compares the installed version on every timer refresh and clears as soon as you're current.

## [0.15.0] - 2026-06-01

### Added
- **Quota usage notifications (opt-in, off by default)**: fires a macOS system notification when usage approaches a threshold, runs out, or recovers ("Almost out / Quota is empty / Quota is back"). Covers both session and weekly quotas for Claude Code and Codex; each threshold alerts once and re-arms after the quota resets. Controlled by one menu toggle; notification text is localized across all five languages in `i18n.json`. Triggered from the existing on-disk usage snapshot — **no network, no API calls**. The packaged `.app` now bundles the UserNotifications framework so alerts are delivered.
- **Pace indicator**: the burn-rate warning line ("at current pace, empty in X") now appends whether you're running some multiple faster than your personal average, or under it — so you can tell at a glance if you're burning hotter than usual.

### Fixed
- **Ignore echoed Codex quota queries (#23)**: in some cases Codex echoes a prior quota query verbatim; older versions treated these echoes as new messages and let them flood the window. They're now detected and skipped.

## [0.14.2] - 2026-06-01

### Changed
- **HTML report merges "Your subscription" and "By tool" into "Your tools"**: the two panels used to describe the same Claude Code / Codex tools separately. Now there's one card per tool — the plan badge and subscription start date sit alongside the share / tokens / cost stats under a single shared header, dropping the duplicate block.
- **Top KPI cards rebalanced**: the TOKENS column now gets the widest slot so the full number (e.g. `2,364,752,661`) never truncates or overflows at any window width, with `tabular-nums` for cleaner digit alignment.

### Docs
- **README overhaul (EN/繁中)**: privacy / requirements and quick start moved to the top, the three install methods presented on equal footing, feature bullets and punctuation trimmed, and the developer guide moved to `docs/DEVELOPMENT`.

## [0.14.1] - 2026-06-01

### Fixed
- **Codex quota stuck on stale values**: `load_rate_limits()` returned as soon as SQLite (`logs_2.sqlite`) had any data, never comparing the newer `rate_limits` in `~/.codex/sessions/*.jsonl`, so the menu bar stayed pinned to the previous day's quota. It now reads both SQLite and JSONL and picks the newest valid entry by `updated_at`, keeping the prior SQLite-preferred behavior when timestamps are equal.

## [0.14.0] - 2026-06-01

### Added
- **"Usage Habits" section in the HTML report**: fully local, zero API. The analysis report now shows a full-width 24-hour activity histogram of when you work, highlighting your peak hour with a plain-language summary ("You most often work with AI around HH:00 and HH:00"). Data comes from the message timestamps in your local Claude Code logs (user / assistant messages only) — **never the conversation content**. Parsing lives in a standalone `persona_loader.py` with a 300s TTL cache.
- **"Stale data" hint on the Codex card**: when the local Codex usage snapshot is older than 15 minutes, the classic panel's Codex card shows an "about N minutes ago" tag plus an info (ⓘ) tooltip. Unlike Claude Code, Codex has no live status-line hook, so its usage numbers come from session logs it writes only intermittently and can lag your real account; the tooltip also explains that staying offline is a deliberate choice so it never burns your tokens. Built from the existing `rate_limits.updated_at` — **no network, no API**.

## [0.13.0] - 2026-05-31

### Added
- **"Progress Concierge" feature** (menu label: "Resume Last Session"): fully local, zero API. When you open a new Claude Code session (`startup` / `/clear`), it automatically hands your last progress to the AI — no need to re-explain. A single menu toggle (off by default, opt-in) installs a Claude Code SessionStart hook (`usage_session_resume.py`, stdlib-only so it runs under macOS's bundled Python 3.9) that reads the project's previous session for **your last request + the commits made + any unfinished todos (if TodoWrite was used)**, assembles a resume prompt, injects it at the start of the new session, and asks Claude to open with "🐾 Picked up where you left off — let's keep going!" so you know it took effect. Wording lives in `i18n.json` (written to a sidecar at install time so the hook stays single-sourced); `setup_hook` handles install/remove/backup/self-heal. The menu item carries a tooltip with the full explanation.
- **Dedicated app icon**: replaces py2app's default rocket; NSAlert dialogs now use the brand icon too (via `setIcon_`).

### Changed
- **Slimmer menu**: the 9 panel themes are collapsed into a "Panel theme" submenu, so the menu is no longer dominated by a long inline list.

### Fixed
- **Broad robustness hardening**: systematically hardened every entry point that reads user files on disk against bad UTF-8, bad JSON, and type drift (numeric strings, non-dict, non-str fields) — covering `setup_hook`, `codex_loader`, the Codex / Claude / rate-limit adapters, the statusline, the history loader, subscription reads and JWT decoding, and the tips loader.
- **WebKit panel fallback**: registered the missing `evaluateJavaScript` block signature on the `loadBundle` fallback path.

## [0.12.1] - 2026-05-29

### Changed
- **File-level cache for the HTML report loaders**: `adapters/claude.py` and `adapters/codex.py` gain an `mtime`+`size`-keyed LRU cache (matching `history_loader`), so generating a report no longer re-parses every JSONL log on each run; the Codex adapter shares one cache between `load_entries` and `load_rate_limits`. Whole-file `OSError` / `PermissionError` / `sqlite3.Error` are now printed to stderr when `AGENTDECK_DEBUG=1` (per-line `JSONDecodeError` stays silent).
- **mypy `--strict` now covers the whole codebase**: removed the mypy exclude for `adapters/`, `analyzer/`, `ui/` and `usage_cli.py` (a ~35% type-checking blind spot), added the missing generics and function annotations, and switched `_group_by_agent` to a PEP 695 type parameter. `mypy --strict` now checks all 70 source files.
- **Three cross-module functions in `adapters/claude.py` are now public API**: `get_claude_dirs`, `extract_project_from_dir`, `parse_jsonl` (previously underscore-private), dropping the matching `# type: ignore[attr-defined]` in `analyzer/reporter.py`.

### Fixed
- Removing the mypy exclude surfaced and fixed a few latent issues: a redundant `parsed_entries` re-annotation left over from the cache change in `adapters/claude.py`, the `agent` loop variable reused with two different types in `analyzer/reporter.py` (inner accumulator renamed `agent_totals`), and a redundant `cast` in `menubar.py`.

### Tests
- Added coverage for `_apply_sort` with the `"time"` sort key (which maps to `None` and is handled per-command).
- Added an i18n key-parity test asserting all five `i18n.json` language sections share the same key set, so a forgotten translation fails CI instead of silently falling back to English.

## [0.12.0] - 2026-05-29

### Added
- **"Your subscription" section in the HTML report**: auto-detects Claude (plan + subscription start date) and Codex (ChatGPT plan + subscription start date) from the local OAuth account files. Only the plan name and start date are read — tokens, emails and other secrets are never touched. When sharing the report, the subscription date is masked together with the "Hide project names" toggle. Adds the `subscription.py` module and its tests.
- **Project-share donut chart in the HTML report**: pure-SVG (zero external deps) breakdown of token share per project; the top 6 projects get their own colour, the rest fold into "Other", and the centre shows the total.
- **"Claude vs Codex" comparison section in the HTML report**: surfaces the per-agent usage (tokens / share / cost) that `build_report_data` already computed but never displayed.

### Fixed
- **Double-counted report cost**: `build_report_data` summed cost once over all entries and then recomputed it per entry inside the loop — effectively doubling the work on large datasets. Now accumulated once inside the loop.
- **Duplicated clipboard code in the report's "copy command" button**: the tip-copy button now reuses the shared `copyText()` helper instead of re-implementing the legacy-browser fallback.
- **Hard-coded TWD rate**: the USD→TWD estimate in the report is now a named `_USD_TO_TWD` constant with a note that it is a display estimate, not a live FX rate.

## [0.11.19] - 2026-05-29

### Added
- **"Hide Codex Section" menu toggle**: the menubar gained a "Hide Codex Section" option that collapses the Codex card across all 9 HTML panels and shrinks popover height per-panel. The preference persists via `NSUserDefaults` so it survives restarts. i18n keys added for all 5 locales. (PR #19, thanks @RayCHWong for the first-time contribution)

### Fixed
- **`HTMLPanel.codex_card_height` is now a required keyword-only argument with no default**: previously the parameter had a `192.0` default, so a new panel that forgot to set its height in `panels/__init__.py` would silently fall back to the default — the Codex card would render at a height that doesn't match the rest of the panel without raising any error. Now declared as `*, codex_card_height: float` (keyword-only, no default), so any missing call site raises `TypeError` at import. All 9 existing panels already pass it by keyword and are unaffected; added `test_html_panel_requires_explicit_codex_card_height` to lock the contract.

## [0.11.18] - 2026-05-28

### Changed
- **Statusline progress bar visual refresh**: progress bar characters switched from `█░` to `■□` (filled / hollow squares), and the color palette moved from standard ANSI green/yellow/red (32/33/31) to 256-color teal/orange/dark-red (42/214/160) for stronger contrast around the 50% threshold — safe / warning / danger states are now distinguishable at a glance. Changes confined to `usage_statusline.py` (`progress_bar()` and `color_by_pct()`); HTML reports and the TUI progress bars are unaffected.

### Docs
- **Traditional Chinese default panel screenshot refreshed**: `docs/繁體中文面板.png` updated to reflect the latest UI (new "Report / Terminal" toggle, per-project cost display, footer attribution).

## [0.11.16] - 2026-05-27

### Fixed
- **Codex usage panel no longer falls back to `--` after a burst of short sessions**: `codex_loader.load_rate_limits()` only scanned the 5 most recent jsonl files via `_recent_jsonl_files()` to find rate_limits. Codex CLI (observed on 0.134.0) writes `payload.rate_limits == null` for short or interrupted sessions (a quick `codex exec` run, Ctrl-C, etc.); when the latest 5 sessions all fall into that bucket, the genuinely-valid prior session gets evicted from the lookup window and the entire Codex block in the popover / TUI renders as `--`. The scan window is widened from 5 to 30 (covers a typical 1–2 day usage range); the first non-null result still early-returns, and the `primary.used_percent` / `secondary.used_percent` parsing path is unchanged. The new Codex CLI 0.134.0 schema fields (`limit_id`, `limit_name`, `credits`, `plan_type`, `rate_limit_reached_type`) are deliberately not parsed — UI doesn't use them. Three new tests cover the "5 null then 6th valid", "all 30 null returns None", and "pick most recent valid" scenarios.

### Fixed
- **Dashed Claude Code project names now decode correctly**: `history_loader._project_from_path` previously replaced every `-` in the encoded directory name with `/`, so `Desktop-claude-tutorial-video` would become `/Desktop/claude/tutorial/video` — a non-existent path. `resolve_project_name`'s fallback then took the last segment, mis-labeling the project as `"video"` instead of `"claude-tutorial-video"`. The decoder now tries the all-slash candidate first; on miss, it DFS-walks the segments, joining adjacent ones with `-` and preferring whichever variant actually exists on disk. When nothing matches, the encoded name (minus the leading `-`) is kept as-is so dashes round-trip (`plain-project` stays `plain-project`). For most users, the JSONL `cwd` field already overrides the project name, so this primarily fixes older entries that lack `cwd`.
- **TUI language detection routed through `usage_lang.detect_lang`**: `tui.py` had its own detector that only returned `zh-TW` or `en` (treating simplified Chinese, Japanese, and Korean as English), and ignored `AGENTDECK_LANG` / `TT_LANG` / `LANG` entirely. The menubar already used `usage_lang.detect_lang()`, so the same machine could show Japanese in the menubar and English in the TUI. The TUI now shares the same detector — all five languages render consistently.

### Internal improvements
- **LRU cap on history / codex loader caches**: `_file_cache` and `_jsonl_cache` were unbounded module-level dicts. As `~/.claude/projects/` and `~/.codex/sessions/` accumulated more jsonl files over time, the menubar's resident memory grew without bound — parsed `UsageEntry` lists never got released. Both caches are now `OrderedDict`s with a 512-entry ceiling: cache hits `move_to_end` to mark MRU, inserts on a full cache `popitem(last=False)` the oldest. The mtime/size invalidation logic and codex_loader's `entry.model` rebind on cache hit are unchanged.

### Development
- **Significantly expanded test coverage**: previously undercovered modules `setup_app` / `ui/tables` / `usage_cli` now have direct unit tests; the suite grew from 234 to 363 tests. No production code was changed.

## [0.11.14] - 2026-05-27

### Fixed
- **Stale update badge clears immediately after upgrading**: `usage_statusline.py:_read_update_hint` only compared the cached `current_version` against `latest_version` without consulting the actual running version. The menubar app's 24h dismiss cooldown returned early before refreshing the cache, so a user already on v0.11.13 would keep seeing "v0.11.5 available" until cooldown expired. `_check_update_in_background` now refreshes `current_version` in the cache on startup (even during cooldown), and if the running version has caught up to `latest_version`, both fields are leveled so the badge disappears immediately.

### Changed (community contributions)
- **Codex usage bucketed by token_count deltas (@ericweichun, #11)**: `analyzer/reporter.py`'s fast path previously parsed Codex `.jsonl` files to extract a cumulative snapshot keyed by session-start timestamp, which diverged from the popover (which uses `codex_loader.load_entries` with per-event delta logic). The reporter now shares the same loader, so today/week/month reports match the popover exactly. Added a reporter-layer test exercising a cross-day cumulative Codex session to verify only the current-day delta is counted.
- **All-Time reports tied to the project range selector (@ericweichun, #15)**: v0.11.6's analyze-bridge refactor left out the All-Time period, so clicking All-Time showed 720h cached data instead of true all-time. The bridge now maps `projectRange === "all"` through `_analysis_period_from_project_range("all") → "all"`, and project history loads with `hours_back=0` for true all-time data. All 9 panels gained a `projectRange === "all"` branch; `project_range_all` i18n keys added across all 5 locales.
- **Manual refresh button queues while busy (@ericweichun, #12)**: previously, pressing refresh while one was already running silently dropped the second request. Now a single follow-up is queued, and the completion `finally` block runs in order: `codex_model = result.get("codex_model", "unknown")`, web language injection, clear the busy flag, then drain one queued refresh.
- **Setup guidance made agent-neutral (@ericweichun, #16)**: the setup button previously gated on `~/.claude/` existence, hiding it from Codex-only users. The check is now "any status-line target available" (`~/.claude/` or `~/.codex/config.toml`); the existing `setup_hook.setup()` flow already auto-detects which agent to configure. Both README variants (zh-TW + en) reworded to agent-neutral phrasing; ja/ko `hook_not_installed` translations filled in.

## [0.11.13] - 2026-05-27

### Changed
- **Removed Codex model footer from popover**: the "· model: gpt-5.5" suffix added in v0.11.6 (`menubar.py:868-870`) misled users into thinking the model was being used *right now*, when in fact it reflects the model of the most recent Codex session with rate_limits data — possibly hours old. Without a timestamp context, this information is noise that can't be acted on. TUI model displays (`ui/tables.py:818,857`) are kept since they live inside different contexts (active session block / idle panel). The `model_label` i18n key and `CodexRateLimits.model` field are preserved; only the popover footer concatenation is removed.

## [0.11.12] - 2026-05-27

### Changed
- **Hook self-heal: broken installs fix themselves, silently**: every startup now runs `setup_hook.self_heal()`, which silently repairs three clearly-safe scenarios: (1) first-run (`is_setup()==False` and no `statusLine` key in settings) → invokes `setup()`; (2) hook script version is out of date (`needs_update()==True`) → `update_hook()`; (3) settings points to a missing hook file with state `us-direct`/`us-forwarder` → re-runs `_copy_hook_script()` + `_copy_forwarder_script()`. When state is `external`/`legacy-tt`, all three skip (no silent override of third-party tools). Each action appends to `settings["usage"]["selfHealLog"]` (FIFO, 20 entries). Failures are swallowed; stderr is printed only when `AGENTDECK_DEBUG=1`.
- **Coexistence prompt consolidated**: when an external statusLine tool is detected, usage shows a single NSAlert with two buttons ("Enable Coexistence Mode" / "Keep Current Setup"). Either button sets `settings["usage"]["forwarderModePromptDismissed"]=True` and the prompt never appears again. Replaces the previous three-button repair dialog in `main.py:health_check()`; the "remind me later (24h cooldown)" path is removed. Users who previously chose "Do Not Ask Again" on the old dialog will be re-prompted once (one click resolves it).
- **`--doctor` hidden CLI flag**: `python3 main.py --doctor` prints a plain-text diagnostic report (English-only for easier GitHub issue searches) covering hook state, version, script file status, status file mtime, external hook detection (recognizes `ccusage` / `lord-kali` keywords), forwarder prompt ack state, last 5 self-heal log entries, and Codex sessions scan count. Hidden from `--help` via `argparse.SUPPRESS` so it doesn't distract typical users. New `doctor.py` renderer module.

### Changed
- **Weekly burn warning no longer over-reacts to short bursts**: previously the weekly warning extrapolated from the most recent 10-minute sample window, so a single large prompt could trigger a scary "8 hours until empty" warning that vanished once the user took a break. The weekly warning now uses a 30-minute sample window with a 30-minute minimum span, requiring sustained high usage for at least half an hour before triggering. Session warnings keep the 10-minute window (session resets are frequent, can't be too strict). `burn_rate.ROLLING_WINDOW_SECONDS` was raised from 15 to 60 minutes so the longer window has enough history.
- **Burn warning text now says "at current pace"**: all 5 languages' burn warning strings now explicitly include "按目前速度 / At current pace / 現在のペース / 현재 속도", making it clear that this is a momentary extrapolation rather than a stable prediction.

## [0.11.10] - 2026-05-27

### Fixed
- **"Launch at login" toggle now takes effect immediately, no reboot needed**: `login_item.enable()` / `disable()` now invoke `launchctl bootstrap gui/<uid> <plist>` / `launchctl bootout gui/<uid>/<label>` in addition to writing/removing `~/Library/LaunchAgents/com.lollapalooza.usage.plist`, so launchd learns about the change right away. Previously only the plist file was touched, so the toggle did nothing until the next reboot, and disabling left a KeepAlive orphan process behind. `launchctl` "already bootstrapped" (exit 17) and "not bootstrapped" (exit 113) are treated as success; other failures log a warning without affecting the plist operation (signatures stay `() -> None`).

## [0.11.9] - 2026-05-27

### Fixed
- **TUI session table no longer crashes on `cost_usd=None`**: widened `ui/tables.py:_fmt_cost` to `float | None` so entries written without a cost (a known path on the Codex side) now render as `--`, matching the popover-side behavior in `panels/web_panel.py`. Previously the `>=` comparison raised `TypeError` and broke the whole table.
- **Update check now handles pre-release versions**: `update_checker._parse_version` now strips pre-release / build suffixes via regex, so `0.11.0-beta.1` / `0.11.0+build.5` no longer return `None` and no longer make `compare_versions` raise. Beta testers receive update prompts correctly. No new package dependencies were added.
- **Pricing falls back to a stale cache when offline**: the fallback order in `pricing.py` is now fresh cache → network fetch → stale cache → hardcoded fallback. Previously a >7-day-old cache combined with no network dropped straight to the hardcoded prices, skewing cost estimates; the real (if stale) historical cache is now preferred.

## [0.11.8] - 2026-05-27

### Changed
- **git worktree entries collapse into the main project**: running Claude Code or Codex inside a worktree (a duplicate working tree of the same repo) no longer splits `usage` and `usage-fix-bug` into two separate rows in the HTML report and TUI ranking. They are now grouped under the main worktree's directory name. A new `project_resolver.py` module (stdlib only, 3-second timeout, falls back to the previous basename behavior when git is unavailable) is shared by `history_loader.py` and `codex_loader.py`. Seeing historical totals merge on first upgrade is the intended behavior.

## [0.11.7] - 2026-05-27

### Changed
- **Pricing cache moved under `~/.agentdeck/`**: the LiteLLM pricing cache now lives at `~/.agentdeck/pricing_cache.json` instead of `~/.claude/pricing_cache.json`, following the principle that agentdeck-owned state belongs in its own directory. The legacy path stays as a read-only fallback for seamless migration. Thanks @ericweichun.

### Fixed
- **Explicit `usage report --help` and unknown-option handling**: previously the CLI silently ignored unknown report options and `--help` still triggered agent detection. Now `--help` returns the help text immediately and unknown options error out cleanly. Thanks @ericweichun.

## [0.11.6] - 2026-05-27

### Added
- **Codex model shown in the popover footer**: the footer now displays the currently detected Codex model; when no model data is available it falls back to `unknown` instead of leaving the state blank.

### Changed
- **Analysis report period follows the Project Usage range**: the Report button now switches output periods with the current project range, mapping 1d to today, 7d to week, and 30d to month. No new UI was added; it uses the existing range control.

### Fixed
- **Japanese / Korean Codex model labels completed**: added the missing ja / ko `model_label` translations so footer model information no longer renders blank in Japanese and Korean UIs.

### Performance
- **Codex today / week / month reports now use tail scanning**: users with many sessions no longer wait for a full history scan when opening reports. Today reports drop from roughly 7 seconds to the 0.03-second range, with week / month benefiting from the same path.

## [0.11.5] - 2026-05-26

### Added
- **Terminal toggle button now changes background when enabled**: previously only the `✓` check mark indicated that the statusLine hook was active; now the button background tints with each panel's accent color too, so the on/off state is obvious at a glance.

### Changed
- **Friendlier button labels for non-developers**: "Analyze" → "Report", "CLI" → "Terminal" (with per-language translations: 終端 / ターミナル / 터미널 / 终端). All five languages updated together.
- **All buttons now have hover feedback**: previously only "Refresh Now" reacted to mouse hover; "Quit", "Switch Panel", "Today", "Report", "Terminal" looked disabled. Hover now produces visual feedback at a graded intensity (primary > secondary > switch).
- **Classic panel large visual refinement**: pushed towards a "macOS system tool" feel — card corners 18→8, tightened spacing, progress bars gained inset track shadow and outer glow, projects list got a relative-share comparison bar (top-3 ranks emphasized), footer status became chip pills, brand-color accent stripe added on the left, brand icons gained background tint and glow.
- **Six themed panels adopt the same UX trio** (matrix / win95 / newspaper / aquarium / cloud_observation / prism_arcade / black_hole): comparison bars, Terminal active-state coloring, button hover. Each panel's own theme art is preserved in full (Matrix green / Win95 pixel / newspaper print / aquarium ripple / cloud / prism rainbow / black-hole orange).
- **Landing page panel gallery expanded from 6 to 9 themes**: added aquarium / prism_arcade / black_hole; classic now uses its own screenshot instead of borrowing `popover.png`.
- **Refreshed all 9 panel screenshots (zh-TW & en)** in the README and on https://aqua5230.github.io/usage/.

### Fixed
- **Analysis reports now follow the menu bar popover language**: clicking Report (formerly Analyze) now passes the menu bar's current language into HTML report generation instead of redetecting from environment variables only, avoiding English fallback when LaunchAgent does not set `LANG`.
- **Visible popovers are repositioned when switching panels**: changing the active theme/panel while the popover is open now closes the old popover, rebuilds the content and size, then shows it again to avoid transient indentation or sizing glitches.
- **Codex project usage and analysis reports now share one counting path**: when the same Codex session appears in multiple JSONL files, usage keeps the newer cumulative token entry; analysis reports now reuse `codex_loader.load_entries()`, and Project Usage includes Codex sessions so the app and report do not disagree for the same local data. Project Usage's Today range now matches the footer's local calendar day, and the footer no longer reloads Codex when the caller already supplied Codex entries.
- **Project Usage header truncation fixed across all 9 panels**: classic & matrix were patched by @ericweichun (#9); this release completes the remaining six (win95 / newspaper / aquarium / cloud_observation / prism_arcade / black_hole). All now use a 2-row grid (icon + title on top, three buttons evenly distributed below) so English "Project Usage" and longer Japanese/Korean titles no longer clip.
- **macOS now opens analysis reports with `/usr/bin/open`**: previously `webbrowser.open()` constructed a `file://` URI, which some browsers refused for paths containing spaces or CJK characters. Switching to `/usr/bin/open` with the resolved path is more reliable. Thanks to @ericweichun (#9).
- **Matrix panel footer clipping**: the ASCII border + raindrop background made the content taller than the default 812 panel height, clipping the "Refresh Now / Quit" buttons. Raised to 880.
- **win95 / newspaper "Resets in X" text was glued to the card edge**: bumped win95 panel height 768 → 800, newspaper → 850, and added padding-bottom to the Claude/Codex card's `.row:last-child`.
- **Four grid panels (aquarium / cloud_observation / prism_arcade / black_hole) — Projects row layout rebuilt**: the original row-as-mini-card design (border + radius + background) fundamentally fought with the new column-spanning comparison bar (the bar always glued to the row card's bottom border; padding / margin / grid-template-rows tweaks all failed). Switched to flat rows with border-top dividers (same as classic), preserving each panel's theme color on the rank chip and background. Also removed the comparison bar from these four panels (grid + row-card + spanning bar is fundamentally conflicting; ROI too low). The other four panels (classic / matrix / win95 / newspaper) keep their comparison bars.

## [0.11.4] - 2026-05-25

### Added
- **statusLine shows an "update available" hint**: after every successful update check, menubar writes the result to `~/.claude/agentdeck-preferences.json` under `last_update_check`. statusLine reads this and renders `🆕 vX.Y.Z available` (cyan) on the model line when a newer version is cached, the cache is fresh (<30 days), and the version isn't on the user's skip list. New `update_available_suffix` translation across all 5 languages (zh-TW「可更新」/ zh-CN「可更新」/ en「available」/ ja「更新あり」/ ko「업데이트」).

### Changed
- **statusLine context-window label format**: `對話窗(1.0M):[bar]` → `對話窗:[bar] 15% / 1.0M`. The capacity moves from a middle parenthetical to a right-aligned suffix, reading more naturally as "15% of 1M".
- **statusLine fast-mode display flipped**: previously both states showed a label (`⚡Fast` vs `/nofast`); now only the *on* state shows `⚡Fast`, off renders nothing — like an AC unit's indicator light: the light *being on* is the signal.
- **statusLine percentages now share the bar color**: previously rendered in neutral gray; now matched to the bar's warning color (yellow / green / red). The number alone tells you the warning level at a glance.
- **statusLine `(X left)` no longer dimmed**: previously rendered with ANSI dim, hard to read on dark terminal backgrounds. Removed dim; parentheses alone now carry the "supplementary info" semantic.

## [0.11.3] - 2026-05-25

### Fixed
- **Read-only CLI commands silently mutated user settings**: `usage daily` / `report` / `sessions` / `dashboard` and other read commands unconditionally called `setup()` or `update_hook()`, potentially writing to `~/.claude/settings.json` or `~/.codex/config.toml` on every invocation. Fix: only `setup` / `unsetup` mutate user settings; other commands now show a one-line "Hook not installed. Run: usage setup" hint when the hook isn't installed.
- **Opus 4.6 / 4.7 cost was underestimated 3× on offline cold start**: `pricing.py`'s fallback table listed Opus as `5e-6 / 25e-6` (input / output per token), but the published Anthropic rate is `15e-6 / 75e-6`. Affected scenario: no pricing cache *and* LiteLLM live fetch fails. Users with network access or a cached price table are unaffected.
- **`adapters/codex.py` sqlite connection leak**: `_load_thread_models()` wrapped the work in `try / except`, but `conn.close()` ran *after* `execute().fetchall()` — any exception in between left the connection dangling. Now uses `contextlib.closing()` to guarantee release.
- **Mid-write crash could leave `~/.codex/config.toml` truncated**: `setup_hook.py`'s `_setup_codex` / `_unsetup_codex` used plain `write_text()`, so a crash or kill during setup could corrupt Codex config. Now uses `mkstemp + os.replace` atomic write, sharing a single module-private helper with Claude settings.

### Changed
- **`analyzer/cost.py` removed**: it was a weakened duplicate of `pricing.py` — bidirectional substring model matching (prone to misclassification), no cache TTL, and an SSL-cert-verification-disabled fallback when fetching the price table (a security concern for cost data). `analyzer/{aggregator,blocks,reporter}` now import `pricing.calculate_cost` directly; the latter accepts a `typing.Protocol` so both `history_loader.UsageEntry` and `adapters.types.UsageEntry` work. Net 76 lines of duplicate cost-calc code removed.

## [0.11.2] - 2026-05-25

### Fixed
- **`usage_cli.py` crashed on every first run** (thanks @will30-blockchain — [#7](https://github.com/aqua5230/usage/pull/7)): `setup(auto=True)` passed a non-existent keyword argument to `setup_hook.setup()`, causing a `TypeError` on any fresh install or after `unsetup`. Users who already had the hook installed were unaffected. Fix: drop the stale `auto=True` kwarg.

### Performance
- **Incremental JSONL parsing**: `history_loader` and `codex_loader` now maintain module-level mtime+size caches and skip re-parsing files whose content hasn't changed, significantly reducing per-refresh disk I/O.
- **Parallel hook forwarding**: `usage_statusline_forwarder` now dispatches all hooks concurrently via `ThreadPoolExecutor`; a single slow or timing-out hook no longer stalls the others. Worst-case latency drops from `n × 5s` to `5s`.
- **Multi-session write protection**: `usage_statusline.py`'s `save()` now acquires `fcntl.LOCK_EX` before writing, preventing concurrent Claude Code sessions from clobbering each other's data.
- **Python path resolution**: `setup_hook` now uses `_find_system_python()` when building hook commands — preferring the bundled `.app` Python, then `/usr/bin/python3`, avoiding the broken Xcode stub that `shutil.which("python3")` can resolve to after an Xcode update.
- **FSEvents-driven UI refresh**: `menubar` now uses a CoreServices `FSEventStream` (via ctypes) to watch `~/.claude/`. Changes to `agentdeck-status.json` trigger `_refresh()` immediately, cutting update latency from up to 60 seconds to milliseconds. `NSTimer` is demoted to a 300-second fallback; silently degrades to timer-only mode if CoreServices is unavailable.

## [0.11.1] - 2026-05-24

### Fixed
- **[P0] Released `.app` crashes on launch on macOS Sequoia / arm64** (thanks @cmhcm — [#6](https://github.com/aqua5230/usage/pull/6)): all three prior releases (v0.10.0 / v0.10.1 / v0.11.0) are affected. Root cause: in py2app builds `i18n.py` is compiled into `lib/python313.zip` but `i18n.json` lives in `Contents/Resources/`. The old `Path(__file__).with_name("i18n.json")` resolved to a path *through* the zipfile and raised `NotADirectoryError` on first read. Fix: new `i18n.packaged_resource_path()` helper prefers the `RESOURCEPATH` env var that py2app injects at launch (pointing at `Contents/Resources/`) and falls back to the source-adjacent path. All four packaged-resource callsites updated (`i18n.py` / `tui.py` / `main.py` / `menubar.py`). Source-mode runs are unaffected.

### Changed
- **Packaging metadata completed**: `pyproject.toml` `py-modules` adds the previously-missing `burn_rate` / `update_checker` / `tips_loader` / `usage_lang` / `usage_statusline_forwarder`, and `packages.find` `include` adds `panels*`. Non-editable installs now ship the full code.
- **`.app` license metadata aligned**: `setup_app.py` `NSHumanReadableCopyright` updated from the stale `MIT License` to `Copyright © 2025-2026 lollapalooza. Licensed under AGPL-3.0-only.`, matching what `pyproject.toml` declares.
- **`pricing_cache.json` path unified**: `analyzer/cost.py` now caches to `~/.claude/pricing_cache.json` (was repo root), matching `pricing.py`. A stray 1.1 MB orphan cache at repo root was removed.
- **Panel names go through i18n**: `panels/__init__.py` exposes an `i18n_key` per panel and i18n.json gains the missing keys across all 5 languages. The "Switch Panel" menu no longer mixes Chinese names into en / ja / ko UIs.
- **Status-file error messages go through i18n**: `usage_client.py`'s "status file not found" and "no quota data yet" hints now route through `_t()`, all 5 languages covered.
- **Analytics CLI read order matches the main app**: `adapters/rate_limits.py` previously only read `~/.claude/tt-status.json`; it now follows the same `agentdeck-status.json` → `usag-status.json` → `tt-status.json` fallback chain as `usage_client.py`.
- **README documents the v0.11.0 update check + GitHub Releases as a network exception**: README.md / README.en.md both gain a new "update check" bullet and list the GitHub Releases API as the second of two network exceptions (the first remains the LiteLLM pricing table).

## [0.11.0] - 2026-05-24

### Added
- **In-app update check (Stage 1)**: On launch, usage pings GitHub Releases for a newer version (rate-limited to once per 24h so you're not nagged every time you open the app). When a newer version is found, an NSAlert shows the version + release notes with three buttons: **Download**, **Later**, **Skip this version**. "Download" opens the Release page in your default browser — manually replace the old `.app` with the new one. (Stage 2 will bring Sparkle-style auto download + replace.)
- **Two new entries in the "Switch panel" menu**:
  - **Automatically Check for Updates** (toggleable): unchecking it disables the launch-time auto check entirely; the manual entry below still works.
  - **Check for Updates Now**: manually triggers a check, bypassing the 24h cooldown and skip-version preference. If you're already up to date, an alert says so; on network error you see "Update check failed".
- Preferences are stored in the existing `~/.claude/agentdeck-preferences.json`, with three new keys: `auto_update_check` (default true), `update_dismissed_at` (Unix timestamp), `update_skipped_version` (skipped version string).

### Changed
- `setup_app.py` now bundles `pyproject.toml` and `update_checker` into the py2app build — so the packaged `.app` can fall back to reading `pyproject.toml` when `importlib.metadata` can't resolve the version.

## [0.10.1] - 2026-05-24

### Fixed
- **Weekly burn-rate warning false positive**: Extrapolating the last 10 minutes of usage slope onto a 7-day weekly quota was too aggressive (e.g. 56% used → projected 5h50m to exhaustion → "Runs out in 5h50m (resets in 4d6h)" warning), since users don't sustain that rate 24/7. Fix: `_quota_row` gained a `warning_max_seconds` parameter, and the three weekly call sites pass a 24h ceiling — projections beyond 24 hours no longer trigger the warning. Session warnings are unchanged.

## [0.10.0] - 2026-05-24

### Added
- **HTML report Share button**: A new Share button in the top-right opens a file-share modal with two actions — "Download .html" and "Copy file path" — so you can send the report via AirDrop / Mail / Slack / iMessage to a colleague or manager. Recipients open it in any browser on mobile or desktop.
- **"Hide project names" toggle on download**: A checkbox inside the share modal (default ON, privacy-first) swaps every project name to `Project 1 / Project 2 / ...` before the HTML is serialized for download. The on-screen report is unaffected.
- **HTML report sponsor section reworked**: Two Ko-fi badges now flank the brand slogan `No cloud. No tracking. Just yours.` (kept in English across all five UI languages). The slogan carries a subtle wobble animation to draw the eye, and the GitHub link (github.com/aqua5230/usage) appears below.

### Changed
- **statusLine second line removed**: The cumulative token totals / cache / cost line has been dropped to simplify visuals. Key info now lives on line 1 (5h / 7d / Context window) and line 3 (session duration, model).
- **HTML report KPI card widths rebalanced**: tokens / cost are now wider; sessions / messages / active days narrower (grid ratio 1.5fr 1.4fr 1fr 1fr 1fr), preventing 9-digit token counts from wrapping.

### Removed
- HTML report footer line `usage · Local-first analytics · Data stays on device` — replaced by the GitHub link in the sponsor section.

## [0.9.1] - 2026-05-23

### Fixed
- **TUI polling never updated after first fetch**: a `continue` in `poll_usage` caused every timeout to jump back to the loop head, leaving the UI frozen at the initial state. Changed to `pass` so the polling path is actually reached.
- **Inconsistent env var name**: `USAG_FORCE_GROUP` (v0.1.x legacy prefix) renamed to `USAGE_FORCE_GROUP` to match all other env vars in the project.
- **Redundant filesystem scans per refresh**: `_refresh_in_background` was calling `history_loader.load_entries` four times per cycle (24h × 2, 168h × 1, 720h × 1). Now loads the 720h superset once and passes it down, eliminating the duplicate I/O.

### Changed
- `pricing.py` User-Agent updated from the stale `usage/0.2` to `usage/0.9`.
- `--setup` no longer prints a "no migration needed" message on clean installs.

## [0.9.0] - 2026-05-22

### Added
- **New "World Cup 2026" panel**: FIFA broadcast HUD style. Top-down green pitch with grass stripes, white field markings (halfway line, centre circle, penalty boxes, corner arcs), dark broadcast scoreboard showing Claude / Codex Session percentages as large numerals (38 px), bidirectional duel bar (Claude ← centre line → Codex) replacing the standard progress bar. Canvas animation: a pentagon-pattern football rolling in the lower pitch area, 12 stick-figure players (6 per team) roaming their zones — the nearest player chases the ball at 0.8 px/frame and kicks it on contact (60-frame cooldown per team), directing it toward the opponent's goal. Bottom section shows a MATCH STATS standings board. Triggers a golden GOAL! celebration overlay when either side's usage hits ≥ 85 %.

## [0.8.0] - 2026-05-22

### Added
- **New "Prism Arcade" panel**: deep purple-black background, Canvas conic rainbow halo rotating slowly, geometric prism shards (triangles/diamonds) drifting randomly, coloured light particles flickering, cards with holographic gradient borders (CSS background-clip technique), full-spectrum rainbow progress bars with sweep animation.
- **New "Black Hole" panel**: pure-black space background, Canvas 2D star field (120 stars with twinkling), rotating accretion disk (orange-yellow-white gradient ellipse, Doppler brighter-left/darker-right), photon ring, event horizon with blue-purple glow, orange particles orbiting the ellipse, amber glass cards.

### Fixed
- **Fix extra space at bottom of three panels**: added `flex: 1` to `.projects-card` in Aquarium, Prism Arcade, and Black Hole so content fills the full panel height.
- **Reduce card opacity in three animated panels**: card background opacity lowered from 0.5–0.75 to 0.14–0.28 in Aquarium, Prism Arcade, and Black Hole so the background animations show through more.

## [0.7.0] - 2026-05-22

### Added
- **New "Midnight Aquarium" panel**: sixth built-in panel with a deep-sea animation theme — Canvas 2D bubbles rising from the bottom (42 bubbles with random drift), 4 CSS jellyfish (floating up/down with cyan glow), bioluminescent particles in the background. Glass-morphism cards with backdrop-filter blur, progress bars with a sweeping light animation. Adds i18n key `panel_aquarium` (all 5 languages).
- **Fix .app language detection**: switched to `NSLocale.preferredLanguages()` instead of `currentLocale().localeIdentifier()` so the bundle language is no longer overridden by `CFBundleDevelopmentRegion = English` — Traditional Chinese users now see the correct UI language when launching the .app.

## [0.6.9] - 2026-05-22

### Added
- **New "Cloud Observation" panel**: fifth built-in panel with a weather-station visual — light blue sky gradient, white cloud layers (with `feGaussianBlur` soft edges), pale contour lines, and translucent glass cards. Light overall tone, with `backdrop-filter` letting the clouds peek through. Adds i18n key `panel_cloud_observation` (all 5 languages).

## [0.6.8] - 2026-05-22

### Fixed
- **Fix .app launch failure when i18n.json is missing**: py2app now includes `i18n.json` in the resource list, and the menu bar / Web panel loaders prefer the `.app` bundle's `Contents/Resources/i18n.json` before falling back to source-tree paths, preventing the `FileNotFoundError` that broke v0.6.0+ launches.

## [0.6.7] - 2026-05-22

### Fixed
- **Burn-rate warning false positives**: after v0.6.6 shipped, real-world testing showed the red warning firing at 1% / 14% / 36% used right after restart, because a 2-point slope based on only 2-3 fresh samples is unstable and low-percent forecasts have huge headroom regardless. Fix adds two guardrails: forecasting only runs when the last-10-minute window holds ≥ 5 samples spanning ≥ 5 minutes; the warning only replaces the reset line when the current percent is ≥ 50%. Otherwise the original "Resets in X" text stays.

## [0.6.6] - 2026-05-22

### Added
- **Burn-rate warning**: when usage projects you'll exhaust a quota before the window resets at your current pace, the normal "Resets in X" line is replaced by a red warning: "⚠ Empty in X (resets in Y)". When you're not burning hot, the panel looks exactly the same as before — no extra noise. Covers Claude Code Session / Weekly and Codex Session / Weekly (all 4 quotas), with theme-matched reds on Classic / Matrix / Newspaper / Win95. Internally it samples percent on a 15-minute rolling buffer and projects from the last-10-minute slope; samples are cleared on quota reset to avoid false alarms.

## [0.6.5] - 2026-05-22

### Added
- **Launch at Login toggle**: the panel-switcher menu (opened from the "Switch Panel" button) gains a checkable "Launch at Login" item. Ticking it makes usage start automatically at next login, so you don't have to relaunch it manually. The .app and source builds each generate the matching LaunchAgent plist; unticking only removes the plist — it never quits a running app.

### Changed
- README "Auto-start on login" section now documents the popover toggle (Traditional Chinese / English).

## [0.6.4] - 2026-05-22

### Added
- **Newspaper panel**: a fourth built-in panel recreating a vintage newspaper front page — aged newsprint background, serif ink type, double-rule page border, newspaper-style section headings, hairline row dividers, solid ink progress bars. Card layout and data logic match the Classic panel; only the CSS styling differs.

### Fixed
- **Traditional Chinese systems detected as Simplified Chinese**: `_detect_language()` read `NSLocale.languageCode`, which returns a bare `"zh"` with no region, so Traditional Chinese systems were normalized to Simplified. It now reads `localeIdentifier` (e.g. `zh_TW`), which keeps the region, so Traditional Chinese systems display Traditional Chinese correctly.

### Changed
- README panel section updated to show all four panels side-by-side (Traditional Chinese / English).

## [0.6.3] - 2026-05-22

### Added
- **Windows 95 panel**: a third built-in panel recreating the classic Windows 95 desktop — teal wallpaper, navy gradient title bars, grey 3D outset windows, chunked segmented progress bars, raised plastic buttons, Tahoma type.
- **Per-panel window size**: `HTMLPanel` gains `width` / `height` parameters so each panel can use a popover size that fits its content (default stays 364×812). The Windows 95 panel is more compact and uses 364×768.

### Changed
- README panel section updated to show all three panels side-by-side (Traditional Chinese / English).

## [0.6.2] - 2026-05-22

### Fixed
- **Matrix panel "Project Usage" folder icon missing**: each card carried an inline `style="--accent: var(--accent)"` — a self-referential cyclic CSS variable. Per the CSS spec, cyclic var() resolves to invalid-at-computed-value-time and unsets the property, so the inline SVG's `stroke="var(--accent)"` had no color and rendered transparent. Claude / Codex cards use `<img>` so they were unaffected, but the projects card's inline SVG folder icon disappeared. `--accent` is already defined on `:root` and inherits to all descendants, so the per-card overrides were meaningless — removing them restores the icon.

## [0.6.1] - 2026-05-22

### Added
- **Matrix panel**: a second built-in panel — black background, neon green type, falling digital rain. Card layout, progress bars, project ranking, and footer all match the Classic panel; only the palette and background differ. Toggle via the `⇄ Switch panel` button in the popover.
- README now shows Matrix panel screenshots (Traditional Chinese / English) side-by-side with Classic.

### Fixed
- Matrix panel title `line-height: 1` clipped CJK ascenders and the `text-shadow` glow (e.g. `專案用量`, `プロジェクト使用量`) at the card edge; bumped to `1.25` so titles render fully in all five languages and stay vertically aligned with the 30×30 icon.

## [0.6.0] - 2026-05-22

### Added
- **Multi-language UI (i18n)**: automatically detects the macOS system language and displays the interface in Traditional Chinese, Simplified Chinese, English, Japanese, or Korean. No configuration needed.
- **`AGENTDECK_LANG` environment variable**: force a specific language (e.g. `AGENTDECK_LANG=ja`) for development and testing.

### Changed
- **License changed from MIT to AGPL-3.0**: modified versions that are distributed must be open-sourced.
- **Attribution footer in popover**: `based on usage by lollapalooza` shown at the bottom of the panel.

### Fixed
- Removed hardcoded Chinese status strings (e.g. `✓ 已同步`) from `usage_client.py`; all status text now goes through the i18n system.

## [0.5.0] - 2026-05-21

### Added
- **Monthly range in project usage**: cycle through Today / 7 days / Month to view per-project token usage and cost over the last 30 days.

### Fixed
- **Project usage cost now calculated correctly**: Claude Code's JSONL does not write a `costUSD` field, so all projects previously showed $0.00. Now uses the same `calculate_cost()` path as the "Today" footer total.
- **Fallback Opus pricing corrected to $5/M**: the offline fallback price for Opus was $15/M; corrected to $5/M to match LiteLLM's actual value.

### Improved
- Project usage SVG icon resized to 30×30 to match Claude Code / Codex icons.

### Removed
- Removed Taiwan, Matrix, ECG, Minimal, and Sketch PyObjC native panels. All panels are now HTML/CSS-based; new panel designs are in progress.
- Removed Antigravity quota tracking (Google OAuth credentials must not be committed to source; feature to be redesigned)

## [0.4.0] - 2026-05-20

### Added
- **Default panel now renders via WKWebView + HTML/CSS**: the classic default panel moved to a shared HTML/CSS layer, paving the way for a future Windows version; macOS still embeds it in `NSPopover` via `WKWebView`.
- **Antigravity quota tracking**: the popover now shows three cards for Claude Code, Codex, and Antigravity; the Antigravity card has two rows for current usage (Session) and weekly cap (Weekly).
- Antigravity buckets with `remainingFraction == 1.0` (unused) now hide reset times, avoiding the API's rolling placeholder from appearing as an endless "reset in ~24h".

### Changed
- `antigravity_loader` now splits quota buckets by reset window: shorter windows become Session and longer windows become Weekly. When Google's API exposes a weekly bucket, Weekly fills automatically.
- WKWebView integration adds a JS bridge (refresh / quit / switch), preload support, and a dark backing layer to remove launch-time white flash; panel switching tears down the web view to break retain cycles.
- Panel buttons now have pressed-depth and subtle scale feedback on click.
- New dependencies: `pyobjc-framework-WebKit`, `pyobjc-framework-Quartz`.

### Removed
- Removed the CoreGraphics `panels/classic.py` implementation in favor of `HTMLPanel`.

### Internal
- Tightened `codex_loader` / `history_loader._as_int` typing with `max(0, int(value))`.
- Use Quartz `CGColorCreateGenericRGB` to create the `CGColorRef`, eliminating the launch-time `ObjCPointerWarning`.

## 0.3.3 — 2026-05-19

### Added
- **Minimal panel**: dark minimal panel inspired by Linear / Raycast. Near-black background (`#0A0A0C`), rounded cards, accent-coloured progress bars (Claude warm-orange / Codex cyan). Each card has a Session row (26pt number) and a Weekly row (24pt), each with a label, percentage text, 2px progress bar, and reset countdown. Footer card presents rate, status, and today's cost as a two-column label-left / value-right layout with horizontal dividers between rows. Three-button bar (Refresh / Quit / Switch panel) uses accent gradient for primary and translucent bordered fill for secondary.

## 0.3.2 — 2026-05-19

### Added
- **ECG panel**: medical-monitor style panel. `ECGView` drives a dual-channel ECG waveform animation via `NSTimer` at 80 ms — LEAD A for Claude Code, LEAD B for Codex. Waveform amplitude scales with quota usage percent; higher burn rate produces more intense rhythms. Text labels and waveform zones are separated into fixed vertical sections so they never overlap.

## 0.3.1 — 2026-05-19

### Added
- **Matrix panel (駭客任務)**: animated digital-rain panel — black background, cascading katakana + digit characters in Matrix green. `MatrixRainView` is driven by an `NSTimer` at 80 ms; each tick draws one bright head glyph and a 10-character fading trail per column. Card areas use a translucent dark-green fill with green borders; all buttons and headers use terminal bracket style (`[ SWITCH ]`, `[ REFRESH ]`, `[ EXIT ]`); rate/status/today labels use uppercase English prefixes.

## 0.3.0 — 2026-05-19

### Added
- **Panel switching system**: a `⇄ Switch panel` button in the popover top-right opens an `NSMenu` of all registered panels; the selected panel applies immediately and is persisted via `NSUserDefaults` (key `usage.activePanelId`), so the last choice survives restarts.
- **Classic panel**: the original two-card + footer layout, with the switch button embedded in the Claude card's top-right and a new `ClassicSwitchButton` that stays legible in both light and dark mode.
- **Taiwan panel**: red-on-white themed panel (a 20-line `ThemeConfig`), with a top header bar containing the TAIWAN flag icon, the "台灣用量監控" title, and the switch button. Popover height grows from 574 → 672 when this panel is active.
- New `panels/` module: `base.py` provides the `Panel` Protocol, `ThemeConfig` dataclass, generic `ThemedPanel`, and `NSUserDefaults` helpers; `classic.py` / `taiwan.py` are concrete panels; `__init__.py` provides the panel registry (`get_panel(id)`, `all_panels()`, with classic fallback for unknown ids).
- New `assets/taiwan.png`, registered in `setup_app.py`'s `resources` list so it ships inside the `.app` bundle.

### Refactored
- `menubar.py` shrunk significantly (1041 → 524 lines): all popover drawing and layout moved into `panels/`; `PopoverViewController` is now a lightweight container that rebuilds its content view from the active `Panel`; `AppDelegate` gains `switchPanel:` / `selectPanel:` and `_set_active_panel_id` to drive panel transitions.

### Tests
- Added `tests/test_panels.py` (11 cases) covering: panel registry contents, each panel's `preferred_size`, `NSUserDefaults` round-trip, unknown-id fallback, `ThemeConfig` application, and `ThemedPanel` height difference with/without a header.

## 0.2.1 — 2026-05-18

### Fixed
- `scripts/install-hook.sh`: wrap paths with `shlex.quote()` when generating the statusLine command, matching `setup_hook.py`. Prevents broken hook installs when the user's Python or hook path contains spaces.
- `pricing.py`: `_pricing_cache` now records its source (cache / fetched / fallback) and timestamp. Fallback results use a short 10-minute TTL so cost estimates no longer stay stuck on stale fallback values after offline startup when the network recovers.
- `menubar.py` / `codex_loader.py`: silent `except` blocks now emit `logger.warning(exc_info=True)` when `AGENTDECK_DEBUG=1`, otherwise stay quiet. Debug sessions no longer mistake parse failures for "Codex not installed".

### Documentation
- `README.md` / `README.en.md`: added a sentence to the pricing table section noting that first launch without a cache does a synchronous fetch and may take ~10 seconds on slow networks, so new users don't think the app is hung.

### Tests
- New `tests/test_main.py` (9 cases) covering `parse_args` and `_apply_outcome` behaviour.
- New `tests/test_menubar.py` (14 cases) covering pure helpers: `format_human_time`, `_format_percent`, `_bar_color`, `_quota_row`, `_missing_row`, `_today_title(mock=True)`, `_empty_state`, `_error_state`, `_popover_size`.
- Added 4 new cases in `tests/test_pricing.py` covering fallback TTL, retry-then-fetched, and no-refetch for fetched / cache sources.
- Test suite grew from 63 → 90 passed.

## 0.2.0 — 2026-05-18

### Breaking Changes
- Internal app identifiers changed from `usag` to `usage`: bundle id, filenames, launchctl label, and `~/.claude/` paths were renamed.

### Added
- `setup_hook.py` now detects and clears old v0.1.x `usag` leftovers: hook script, settings statusLine, backup key, and status file.
- `install-launchagent.sh` / `uninstall-launchagent.sh` now clean the old LaunchAgent plist and label automatically.
- `usage_client.py` now falls back to the old `usag-status.json` path for upgrade compatibility.

### Fixed
- Public app naming and internal bundle identifiers are now consistently `usage`.

## 0.1.11 — 2026-05-18

### Fixed
- `setup_app.py` now packages `usag_statusline.py` so the `.app` bundle ships the hook source.
- `setup_hook.py` now resolves the hook source in both source-tree mode and `.app` bundle mode.

### UI
- The popover now shows a one-click "立即安裝 hook" recovery button when the status file is missing.

## 0.1.10 — 2026-05-18

### UI
- Progress bars now change colour based on usage level: below 50% keeps the brand colour, 50–80% shifts to amber, ≥ 80% turns red.

### Fixed
- `codex_loader.py`: use last token-event timestamp for `hours_back` filtering; per-file fault-tolerant sort.
- `history_loader.py`: composite dedup key when id fields are absent; reject bool and negative token values.
- `usage_client.py`: guard `rate_limits` sub-fields against non-dict values.
- `setup_hook.py`: validate settings before writing; safely rebuild backup field if not a dict.

### Documentation
- README: corrected three factual inaccuracies (network claim, Codex data source, cost is an estimate).
- README: added Quick start table, Download the app section, and Troubleshooting table.

## 0.1.9 — 2026-05-18

### UI
- Progress bars now change colour based on usage level: below 50% keeps the brand colour (Claude orange / Codex cyan), 50–80% shifts to amber, ≥ 80% turns red.

### Fixed
- Sync status label changed from `usag-status` to `usage` to match the public-facing project name.
- `setup_hook.py`: wrap interpreter and hook paths with `shlex.quote()` so hooks work when the project directory contains spaces (PR #1, thanks @DennisWei9898).
- `usag_statusline.py`: replace `datetime.UTC` (Python 3.11+) with `timezone.utc` for compatibility with macOS system Python 3.9 (PR #1, thanks @DennisWei9898).
- `codex_loader.py`: use the last token-event timestamp for `hours_back` filtering so long sessions no longer drop recent tokens; per-file fault-tolerant sort so a single bad file doesn't break the entire session scan.
- `history_loader.py`: fall back to a composite dedup key when `message_id` / `request_id` is absent; reject bool and negative token values.
- `usage_client.py`: guard `rate_limits` and its sub-fields against non-dict values.
- `setup_hook.py`: validate `settings.json` structure before writing; safely rebuild the backup field if it is not a dict.

### Documentation
- README: replaced mainland Chinese phrasing ("打API", "打網路") with standard Taiwanese usage ("呼叫 API", "連網路").

## 0.1.8 — 2026-05-18

### UI
- Popover redesign:
  - Claude Code / Codex cards now show a branded icon in the header (`claude.webp` / `codex.webp`).
  - Card surfaces and progress fills switched to gradient (`NSGradient`); accent colours brightened (Claude leans warm orange, Codex leans cyan).
  - "Refresh now" and "Quit" buttons replaced with a custom `ActionButton` that draws primary / secondary styles (primary uses the accent gradient, secondary uses a translucent bordered fill).
  - Rate / status / today-cost line wrapped in its own card so the three sections share one visual language.
  - Spacing, weights, tracking, and muted colours re-tuned for stronger contrast in both Light and Dark Mode.

### Packaging
- `setup_app.py` declares `claude.webp` / `codex.webp` as py2app `resources` so the `.app` bundle ships the icons.
- `menubar.py` resolves icon paths via `NSBundle.mainBundle().pathForResource_ofType_`, so both the dev deployment (LaunchAgent runs `main.py` directly) and the `.app` bundle find the assets.

## 0.1.7 — 2026-05-18

### Documentation
- README now ships 5 badges (CI status, latest release, Python version, platform, license).
- README's "How it gets the data" section now includes a mermaid diagram visualizing the `Claude Code → hook → JSON file → usage` chain, with `Anthropic API` explicitly drawn as **never called** (dashed broken line).
- Added bilingual `CONTRIBUTING.md` / `CONTRIBUTING.en.md`: spells out what issues / PRs should include, the three checks required before merge, off-limits technical identifiers and UI constants, the bilingual CHANGELOG rule, and commit message style.

### Tests
- Added three new test files covering the three highest-risk "I/O / parse boundary" modules (previously zero coverage, the same class of code that produced the 0.1.2 → 0.1.3 "change one place, miss another" bug):
  - `tests/test_usage_client.py`: `_read_status_file` with both paths missing / `USAG_STATUS` bad JSON / fallback to TT_STATUS; `_build_snapshot` missing fields / percent out-of-range clamp; `ClaudeUsageClient` outcomes in mock and real mode.
  - `tests/test_codex_loader.py`: `load_entries` with missing sessions dir / valid JSONL / `hours_back` cutoff filter / bad JSON line / missing fields / `_parse_timestamp` across three ISO 8601 variants; `load_rate_limits` returns None when file missing / parses primary + secondary windows.
  - `tests/test_setup_hook.py`: `setup` in a clean env / existing custom statusLine gets backed up / idempotent on repeat; `unsetup` restores backup / behaves cleanly when never installed; `_is_usag_hook` discriminator.
- All tests use `monkeypatch` to redirect path constants; **real `~/.claude` and `~/.codex` are never touched** (verified by before/after mtime comparison).
- Test count: 44 → 60. Runtime: 0.04s → 0.08s.

## 0.1.6 — 2026-05-18

### Changed
- Public-facing name unified from `usag` to `usage`, matching the GitHub repo:
  - `pyproject.toml`'s `name` changed from `"usag"` to `"usage"` (so PyPI / `pip list` now show `usage`).
  - `README.md` / `README.en.md` headers and prose now say `usage`.
  - `.github/ISSUE_TEMPLATE/bug_report.md` updated likewise.
- **Intentionally unchanged** (to avoid breaking existing installs): all file paths, settings keys, and binary names keep the `usag` prefix — `~/.claude/usag-status.json`, `~/.claude/usag-statusline.py`, `~/Library/Logs/usag/`, `com.lollapalooza.usag` (LaunchAgent label), `usag.app` (bundle), `USAG_DEBUG` (env var), `settings.usag.previousStatusLine` (JSON key) are all untouched. The technical short name is `usag`; the public name is `usage`.

## 0.1.5 — 2026-05-18

### CI
- Bumped `actions/setup-python` from v5 to v6 (v6 runs on Node.js 24). GitHub had been warning that v5 runs on Node.js 20 and the runner will force Node 24 after 2026-09-16; pre-empting the breakage.

### Documentation
- `pyproject.toml`'s `description` was rewritten from "在 macOS 終端機顯示 Claude Code 用量的繁中小工具" (terminal-only) to "usage — 在 macOS menu bar 顯示 Claude Code 用量的繁中小工具（也提供終端機 TUI）". The old description misrepresented the project as terminal-only; the new one reflects the menu-bar-first reality and aligns the displayed project name with the repo.

## 0.1.4 — 2026-05-18

### CI
- Release workflow (`.github/workflows/release.yml`) is now self-healing: after a tag is pushed, if the matching GitHub release does not exist yet, the workflow first creates it via `gh release create` (empty notes, target set to the tag's ref) and then uploads `usag.app.zip`. The "workflow assumes release already exists, upload fails" trap hit during 0.1.3 won't recur.

### Build
- Tightened `menubar.py` mypy config from a blanket `# mypy: ignore-errors` to `disable-error-code="import-untyped,misc"`, which only suppresses PyObjC's missing stubs and dynamic base-class errors. Real type errors (the class of bug behind `tracker.sample`'s `AttributeError`) will now be caught.

## 0.1.3 — 2026-05-18

### Changed
- Popover redesigned: Claude / Codex sections now sit in subtle inset cards, with refined spacing, font weights, and muted footer text. Card fill adapts to Dark / Light appearance.
- `docs/popover.png` updated to the new look.

### Fixed
- Live data no longer collapses to `--` with `狀態：錯誤 (AttributeError)`. The stale `self.tracker.sample(...)` call in `menubar.py` (left over from 0.1.2's `sample()` removal) raised `AttributeError` on every successful refresh; dropped the call. `tracker.group()` already reads history entries directly.

## 0.1.2 — 2026-05-17

### Changed
- `pricing.py`: pricing cache moved from the package directory to `~/.claude/pricing_cache.json` so the read-only `.app` bundle can refresh the cache.
- Applied `ruff format` across the project (formatting only; no logic changes).

### Removed
- `UsageRateTracker.sample()` dead code (was a no-op called from `main._apply_outcome`).

### Build
- `.gitignore` now excludes `*.egg-info/` and `.pytest_cache/`.

## 0.1.1 — 2026-05-17

### Added
- py2app `.app` bundle build config (`setup_app.py`, `build_app.sh`) so users can run usag without a terminal.
- GitHub Actions release workflow (`release.yml`) automatically builds `usag.app.zip` and attaches it to each tagged release.
- English README (`README.en.md`) and a language switcher at the top of both READMEs.

## 0.1.0 — 2026-05-17

First public release on GitHub.

### Added
- pytest test suite under `tests/` covering `pricing`, `history_loader`, and `usage_rate` (44 tests, 89% line coverage).
- CI runs `pytest -v` after ruff and mypy.
- GitHub Actions CI runs `ruff check` and `mypy` on push to main and pull requests (macos-latest runner, uv-managed deps).
- `USAG_DEBUG=1` environment variable enables warning-level logger output for the previously silent OSError sites.
- Issue templates (bug report, feature request) and pull request template under `.github/`.

### Changed
- `menubar.py`: I/O moved off the AppKit main thread (background `threading.Thread` + `performSelectorOnMainThread_withObject_waitUntilDone_`), eliminating the periodic UI freeze on each refresh tick. A `_refresh_in_flight` flag prevents re-entry.
- `usage_rate.py`: 30-second TTL cache for `group()`; stops re-scanning the last hour of JSONL on every TUI tick.
- `menubar.py`: divider lines re-centered between provider blocks (first_y=178, second_y=352). "今日" status line returned to 12pt to match the rest of the footer.
- README: use `python3` instead of `python` (the uv venv only ships the `python3` symlink); documented `USAG_DEBUG`.

### Fixed
- `setup_hook.py` and `pricing.py` use atomic writes (`tempfile.mkstemp` + `os.replace`); a crash mid-write no longer corrupts `~/.claude/settings.json` or `pricing_cache.json`.
- `install-launchagent.sh` uses `BASH_SOURCE` to resolve the project directory; previously broke when run from anywhere other than the project root.
- `uninstall-launchagent.sh` removes logs from `~/Library/Logs/usag/` (the actual location), not from the project directory.
- `pricing_cache.json` expires after 7 days based on mtime, so stale prices don't linger after a model price drop.
- Seven previously silent `except OSError` sites in `pricing.py`, `codex_loader.py`, and `history_loader.py` now log a warning before swallowing the error.

### Removed
- `blocks.py` — unused dead code.
