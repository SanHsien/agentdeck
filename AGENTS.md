# AGENTS.md

本檔是 **SanHsien/agentdeck** 的 AI coding agent 主要維護規則。技術細節見 [`docs/DEVELOPMENT.zh-TW.md`](docs/DEVELOPMENT.zh-TW.md)；移植與 fork 流程分別見 [`docs/PORTING.zh-TW.md`](docs/PORTING.zh-TW.md)、[`docs/FORK.zh-TW.md`](docs/FORK.zh-TW.md)。

## 專案定位

**agentdeck** 是 Windows-only 的 AI coding cockpit：以系統匣 / WebView2 為主要介面，集中 Claude Code、Codex、Antigravity 額度狀態，並提供 AI Council、persona 安裝、工作續接與本機報告。

本 repo 是 [`aqua5230/usage`](https://github.com/aqua5230/usage) 的 fork，依 **AGPL-3.0-only** 獨立維護。上游來源、修改聲明與 attribution 以 [`NOTICE.md`](NOTICE.md) 為準。

## 硬性邊界

- **Windows-only**：不要把 macOS menu bar、PyObjC、`.app` 或 macOS build 路徑重新接回正式產品。需要對照上游行為時讀 `reference/upstream-macos/`。
- **不呼叫 Anthropic / OpenAI usage API**：Claude Code 與 Codex 額度讀本機資料。Antigravity 額度只執行官方 CLI 的 `agy usage --json`（舊版退回 `agy -p /usage --output-format json`），不讀取、不刷新、不轉送其 OAuth token（Antigravity 條款第 6 條，`GLOBAL_RULES.md` 第 14 條）。
- **不碰真實使用者資料做測試**：測試不可寫入實際 `~/.claude/`、`~/.codex/`、`~/.cursor/` 或 Windows 排程；使用 fixture / temp path / monkeypatch。
- **保留 AGPL 與 attribution**：不得移除 `LICENSE`、`NOTICE.md` 或上游著作權聲明。
- **不提交私密資料**：token、OAuth credential、session、真實對話、個人專案紀錄、本機 cache / vendor binary 不得進 Git。
- **不把 local-first 說成 fully offline**：Antigravity quota、公開服務狀態、價格表與 GitHub 更新檢查會連網；AI Council 啟動的 provider CLI 也依 provider 自身行為連網。

## 重要相容性不變式

### 安裝到使用者環境的 hook

以下檔案會被複製到使用者環境並由系統 Python 執行，必須留在根目錄且維持 stdlib-only：

- `usage_statusline.py`
- `usage_statusline_forwarder.py`
- `usage_session_resume.py`
- `usage_terse_mode.py`
- `usage_terse_reminder.py`

`usage_statusline_agy.py` 也必須維持 stdlib-only。改動 hook 安裝 / 解除流程前，先讀 `setup_hook.py`、`session_hooks.py` 與對應測試；不得用真實設定做驗證。

### 語言

正式 UI 只出貨：

- `zh-TW`
- `en`

所有使用者可見字串走 `i18n.json`。新增 key 必須兩語一起補；中文 locale（含簡體）目前統一映射到 `zh-TW`。若改 locale normalization，要同步檢查 stdlib-only hook 中的複本與 `session_hooks.py`。部分 stdlib-only hook 因不能 import 共用模組，會各自保留 locale normalization，改語言映射時搜尋：`usage_lang.py`、`usage_statusline.py`、`usage_session_resume.py`、`usage_terse_mode.py`、`usage_terse_reminder.py`、`session_hooks.py`。

### 產品名稱

新寫入的使用者資料與對外名稱使用 `agentdeck` / `AGENTDECK_*`。內部仍有 `usage_*`、`menubar_*` 等歷史模組名與 migration fallback，除非有完整遷移方案，不要只為了品牌一致性大規模改名。尤其不要移動會安裝到使用者環境的 root hook，也不要刪除仍有 migration / fallback 測試覆蓋的歷史路徑。

## 架構地圖

- `main.py`：CLI / tray / TUI 入口
- `wintray.py`、`win_tray_menu.py`、`win_modal.py`：Windows tray / WebView2 UI 外殼
- `panels/`、`assets/panels/`：面板註冊、payload 與共享前端核心
- `providers/`：Claude / Codex / Antigravity 等資料來源
- `state/`：純狀態投影
- `council/`：AI Council session、CLI bridge、Windows 視窗
- `persona_store.py`、`personas/`：跨工具 persona 定義與安裝
- `setup_hook.py`、`session_hooks.py`：Claude / Codex companion hook 設定
- `adapters/`、`analyzer/`、`ui/`、`usage_cli.py`：報告子系統
- `scripts/`、`tools/`：建置、文件 parity、size gate、upstream 檢查
- `tests/`：pytest 回歸測試

逐模組陷阱不要堆在本檔；需要時讀 [`docs/DEVELOPMENT.zh-TW.md`](docs/DEVELOPMENT.zh-TW.md)。

## 常用指令

環境以 `uv.lock` 為準：

```powershell
uv sync --frozen --group dev --extra windows

uv run --no-sync python main.py            # tray
uv run --no-sync python main.py --mock     # fake-data preview
uv run --no-sync python main.py --tui      # terminal UI
uv run --no-sync python main.py --doctor   # environment / hook diagnostics
uv run --no-sync python usage_cli.py report

pwsh tools/dev_check.ps1                    # normal pre-PR validation
pwsh scripts/build_windows.ps1              # Windows bundle
```

單獨測試：

```powershell
uv run --no-sync pytest tests/test_usage_client.py::test_name -v
```

## 主要資料流

```text
Claude Code statusLine
        │
        ▼
usage_statusline.py ──> ~/.claude/agentdeck-status.json ─┐
Claude Desktop ───────> plan-usage-history.json ──────────┤
                                                         │
Codex ~/.codex/* ───────> providers/codex_loader.py ─────┼─> state / wintray / TUI
                                                         │
Antigravity `agy usage --json` > providers/* Antigravity loader ┘
```

Claude / Codex 的 quota path 是 local-first。Antigravity 是例外：額度要連網，但連線由官方 `agy` CLI 自己發出，agentdeck 只讀它的 stdout。

## 高風險模組

| 位置 | 注意事項 |
|---|---|
| `setup_hook.py` / `session_hooks.py` | 會修改使用者工具設定；必須有 backup / restore / idempotency，測試只用 temp path。 |
| `providers/codex_loader.py` | Codex 本機資料契約與 `CODEX_HOME` 路徑處理；不要寫回 provider 資料。 |
| Antigravity provider | 只能經官方 `agy` CLI 取資料；不得讀取、刷新或轉送 OAuth token（含 Credential Manager、token 檔）；測試一律 mock subprocess，不得呼叫模型。 |
| `wintray.py` | Windows tray / WebView2 orchestration；DPI 座標與 monitor work area 容易出錯，邏輯盡量下沉可測 leaf module。 |
| `council/` | 會啟動 provider CLI；處理 subprocess lifecycle、取消、timeout、唯讀附件邊界時要補測試。 |
| `persona_store.py` | 寫 Claude / Codex / Cursor agent 目錄；同名檔案必須先備份，回報實際寫入位置。 |
| auto-resume / Windows Scheduler | 預設關閉；一次性任務要能清理，不能把 7-day quota 用盡視為應自動續跑。 |
| `update_checker.py` / 外部連結 | URL 必須綁定預期 host / repo；不要退回只驗 scheme 或 substring 的檢查。 |

## 開發原則

- 一般變更直接推 `origin/main`，不開功能分支、不開維護 PR（2026-08-22 起）。只有在需要他人審查、或改動風險高到值得先讓 CI 在 PR 上跑一輪時，才退回 **branch → PR → CI → merge**。
- 修 bug 先做最小修補並補對應測試；不要因為看見歷史命名或長檔案就順手大重構。
- 新 UI 行為的邏輯優先放可測試的 leaf module；`wintray.py` 維持 UI orchestration，不繼續堆難測判斷。
- 影響設定檔、persona、hook、排程或 provider credential 的寫入流程要特別檢查 backup / rollback / idempotency。
- 純文件、維護規則或 metadata 整理**不需要機械式 bump version 或發 Release**。
- 真正的使用者可見 runtime / binary 變更，依 [`CONTRIBUTING.md`](CONTRIBUTING.md) 與 release workflow 的 SemVer 規則決定版號。
- 不為了「更完整」新增新的 governance workflow；現有 CI、CodeQL、ClusterFuzzLite、Scorecard、Release 與 upstream-check 已足夠。
- **合併任何 PR 前先讀 diff**（包含 Dependabot 開的）：`gh pr diff <編號>`。CI 綠燈證明的是「測試沒紅」，不是「改了什麼、該不該進 main」——lockfile 的連鎖升級、transitive major、跨出宣告範圍的變更，只有讀 diff 看得到。核准或合併訊息要寫出讀到什麼、為什麼可接受。

## 上游更新

上游仍活躍。收到「上游更新檢查」issue 時：

1. 逐筆判斷 commit 是否符合 Windows-only 產品方向。
2. 採用時更新程式與 `docs/UPSTREAM.md` 的 reviewed / merged 狀態。
3. 不採用時在 `docs/UPSTREAM.md` 留下 skipped 理由。
4. 只有當取捨具有長期架構 / 產品意義時才補 [`docs/DECISIONS.md`](docs/DECISIONS.md)，不要每個 skipped commit 都製造決策文件噪音。

macOS-only commit 通常不採用，但可以作為 Windows 移植的行為參考。是否移植以**產品價值與 Windows 可行性**判斷，不需要為追平上游而自動搬完所有功能。

## 文件分工

- `README.md` / `README.en.md`：產品入口、下載、核心能力、必要資料 / fork 邊界
- `ROADMAP.md` / `ROADMAP.en.md`：產品方向與未來工作
- `CHANGELOG.md` / `CHANGELOG.en.md`：正式版本的使用者可見變更
- `docs/DEVELOPMENT*`：架構、環境、驗證、打包
- `docs/PORTING.zh-TW.md`：Windows 移植方法
- `docs/UPSTREAM.md`：上游審視狀態
- `docs/DECISIONS.md`：耐久性的產品 / 架構決策
- `NOTICE.md`：fork attribution、AGPL 修改聲明、資料與第三方來源
- `SECURITY*`：漏洞回報與支援政策
- `REVIEW_Claude.md` / `REVIEW_Codex.md`：特定時間點的專案覆核，不是每個 bug 的強制流水帳

只更新**真正受本次變更影響**的文件。雙語公開文件若其中一邊有實質內容變更，另一邊要同步；CI 會檢查主要 `##` 章節數 parity。

## 驗證

Windows / PowerShell：

```powershell
uv sync --frozen --group dev --extra windows
pwsh tools/dev_check.ps1
```

`tools/dev_check.ps1` 應涵蓋與 CI 對齊的主要 gate。需要單獨定位時可跑：

```powershell
uv run --no-sync ruff check .
uv run --no-sync mypy .
uv run --no-sync python scripts/check_doc_parity.py
uv run --no-sync python scripts/check_file_size.py
uv run --no-sync pytest -q
```

涉及 Windows UI、DPI、tray、WebView2、Windows 排程、真實 provider CLI 或正式打包的變更，若自動測試不足，必須明列還需要的 Windows 實機 smoke；沒有實機證據時不要宣稱已完成該層驗收。

## 對外邊界：PR 只打本 fork

- **PR、push、release 一律指向 `SanHsien/agentdeck`。** 對上游 `aqua5230/usage` 開 PR、push 或發 release
  需要維護者在當次對話明確同意回貢；「fork 一份」「建開發環境」「比照其他 repo」都不是同意。
- 根因是機制不是粗心：`gh` 在 fork clone 的**預設 repo 就是上游**（`gh repo set-default --view` 會回
  `aqua5230/usage`），裸跑 `gh pr create` 必然打上去。每個 clone 先跑一次
  `gh repo set-default SanHsien/agentdeck`。
- 開 PR 仍明寫 `gh pr create --repo SanHsien/agentdeck --base <分支> --head <分支>`，並**讀輸出的 URL**，
  owner 必須是 `SanHsien`。不是就立刻 `gh pr close` 留言道歉說明，再對 origin 重開。
- 2026-08-22 一天內兩個工作階段各誤開一個上游 PR（`lidge-jun/opencodex#2373`、
  `hamanpaul/paulsha-cortex#787`）。批次跑多個 repo 時最容易略過確認，而那正是兩次出事的場合。

## 依賴新鮮度：紅燈的兩條正當出口

每月的依賴新鮮度檢查比對的是**宣告**與現行版。當某個下限**不該**跟著現行版走時，只有兩種
留下理由的做法：

- **維持宣告**：在宣告那一行加 `# freshness-hold: <理由>`。用於長期政策（例如矩陣還有舊
  Python、或這個下限就是我們要的）。
- **已延後**：在 `.github/dependency-deferrals.json` 加
  `{"deferredLatest": "<當時看到的版本>", "reason": "<為什麼這次不升>"}`。PyPI 一超過該版本，
  延後自動失效、報告恢復提醒——所以不會變成永久靜音。沒有 `deferredLatest` 的條目直接忽略。

**不要用調高下限的方式讓紅燈消失**：宣告是相容性承諾，不是消音鍵。

## 路線圖

- `ROADMAP.md` 是本 repo 後續工作的單一真相源。完成或新增工作時，在同一個 commit 更新它：做完的列刪掉、新工作加進去。不要在其他文件另列待辦。
