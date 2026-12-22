# 變更紀錄 (Changelog)

繁體中文 · [English](CHANGELOG.en.md)

本檔記錄 agentdeck 所有重要變更。格式參考 [Keep a Changelog](https://keepachangelog.com/)，
版號遵循[語意化版本 2.0.0](https://semver.org/lang/zh-TW/)。

## [Unreleased]

### 變更
- Antigravity 額度改由官方 CLI 取得：執行 `agy usage --json`（agy 1.5.22 前退回 `agy -p /usage --output-format json`），兩者都不呼叫模型。依 Antigravity 條款第 6 條，agentdeck 不再讀取、刷新或轉送 Antigravity 的 OAuth token，也移除了 Credential Manager／token 檔讀取、內建 OAuth client 常數與直連 Google 內部額度端點的程式；額度群組、百分比與重置時間的解析不變。診斷與保活只確認 `agy` 執行檔存在，保活登入失敗後改為 `agy usage` 成功才重新嘗試。`SECURITY*.md` 同步移除相關端點與憑證段落。

### 修正
- **Claude Opus 5.6／Sonnet 5.6 補上離線價格與短名。** 沒有最新的下載價格表時，這兩個模型的用量原本會被算成 $0。
- Antigravity 保活遇到登入失敗後，等儲存憑證改變才重試；只保存摘要，執行期間登入不封鎖新憑證，保留五小時派送冷卻。報表辨識現行模型尾碼與 gemini/ 價格鍵，補 Flash 3.8、Argon 4、Hydrogen 4 短名；狀態列新增 xhigh 兩語標籤。修正模型 enum 誤算輸入、思考／回覆欄位顛倒，缺回覆欄位時從總輸出扣除思考，並重建舊解析快取。移植上游 PR #318／#319 的保活部分及 #327／#328 的適用修正。
- Codex 子代理不再因沒有父檔用量重播而整份漏算；保留重播排除與父檔缺失防護，更新解析與年度快取。Antigravity 狀態列分兩行顯示額度與模型／對話窗，重置時間帶當地時鐘，跨日補日期，窄終端保留降階。離線價目與報表短名補上 Fable 5.2。精簡模式補上讀一遍就懂、保留連接詞與避免行話的兩語規則，開場／提醒 hook 升至 1.5／1.3。移植上游 PR #306–#310 的適用修正。
- Antigravity 保活在離線時略過 CLI，不寫入派送時間；連線檢查支援 HTTPS／all proxy，DNS 與 TCP 等待共用三秒上限。Gemini 缺失時不使用其他群組的窗口觸發保活。額度端點回傳 401 時清除記憶體 token 快取，非 UTF-8 快取不再阻止重新探測。部分移植上游 PR #297、#303、#304。
- Codex 更新時間在四款主題中改用次要文字色並移除警告符號，保留資訊提示；繁中標示更新時間，英文使用 min／hr。Antigravity、Grok 與歷史讀取錯誤保留警告樣式。Classic 柔化卡片與標題、調整額度列間距與範圍按鈕、簡化當日合計並提升深色模式來源標示可讀性；繁中 session 標籤改為「5 小時」。部分移植上游 PR #295。
- 續接摘要排除 `!` shell 命令，僅列入有後續成功工具結果的 commit 與編輯（resume hook 1.11）。外部狀態列不再阻止已啟用的 session hook 自動修復；狀態列開關保留外部命令與備份，Windows 顯示安裝失敗及開機啟動設定錯誤。系統匣可選 50／70／80／90／95% 通知門檻，保留自訂門檻與通知狀態，至少保留一項，新增低於目前用量的門檻不立即補發。移植上游 PR #289–#292 的適用修正。
- Antigravity 新對話只寫入 SQLite WAL 時也會更新用量；Codex 相對重置時間錨定事件時間，畸形狀態 JSON 改讀備援。終端報表使用當地時間與日期，全零用量不再除以零，消耗速率排除快取讀取。發版先核對 tag 與專案版號，離線價目補上 gpt-6-astra-law。hook 自我修復保留較新版本，更新狀態列時也不降版 forwarder。移植上游 PR #280、#287 的適用修正。
- 狀態列關閉後不再被自動裝回；解除安裝可還原停用前的外部狀態列。Codex 設定只允許修改目標鍵，拒絕改寫多行指示中的假表頭，並回讀確認結果；還原失敗時保留備份。CLI 排序略過資料沒有的欄位，專案當日用量改以各午夜的當地偏移計算，修復夏令時間切換日漏算。部分移植上游 `709ed56d`。
- Claude Code 只回報單一額度窗口時持續更新，不再被舊快取蓋掉。過期窗口保留一個週期供 0% 顯示與恢復通知，之後移除；已啟用的窗口續開記住真實重置時間，未知時間與無五小時額度的方案不會誤啟動。畸形窗口仍走備援，報表不再因此崩潰。移植上游 PR #274、#278、#279；保留較新的 Claude Desktop 樣本優先規則。

## [0.43.0] - 2026-11-08

### 新增
- **新增 `main.py --doctor --json` 問題回報診斷。** 沿用狀態投影並附上環境、hook 與本機資料檔診斷，輸出 schema v1；預設遮蔽路徑與敏感自由文字，無需啟動 UI 或修復設定。
- **新增 `main.py --status --json` 命令列查詢，輸出版本化健康與額度 JSON。** 方便排程與外部腳本自動讀取 Claude、Codex、Antigravity 額度與健康狀態，預設遮蔽使用者名稱、路徑與敏感憑證。

### 修正
- **離線價格表補上 gpt-6.1-sol 與 Haiku 5.5，Sonnet 5.5 快取讀取價下修為 $0.10/Mtok，Grok 模型改查 `xai/` 價目鍵。** 取自上游 `45c5e55`、`de053b3`、`a74f6c1`、`c36d259`。
- **專案名稱解碼認得含 `-`、`.`、非 ASCII、emoji 與超過 200 字被截斷的目錄。** 取自上游 `2229d95`、`fb46534`。
- **同專案開多個 Claude Code 視窗時，接續對話 hook 不再把鄰居正在跑的 session 交給新視窗。** hook 升 1.9，已安裝的副本會自動換新。取自上游 `121ac55`、`bef2f7b`。
- **額度保活的背景 ping 不再觸發使用者的 hook，也不會出現在 `/resume` 清單。** 取自上游 `5657c7e`、`ddf2ac0`。
- **面板與系統匣的「結束」不再顯示缺字方框。** 取自上游 PR #158。
- **WebView2 設定檔固定放在 `~/.agentdeck/webview`。** 取自上游 `3ce97a2`。
- **離線價格表補上 gpt-6.1-terra；面板標題的 g、y 不再被切掉；接續 hook 跑 git status 時停用 repo 指定的 fsmonitor，避免開啟惡意專案時執行其程式（hook 升到 1.10）。** 取自上游 `b495eb3`、`75e1afe`、`cd1ce70`、`1c78dc4`。
- **改寫 Codex `config.toml` 前先驗證新內容仍可解析；遇到 `features = { hooks = false }` 或 `features.hooks = false` 這類寫法就保持原檔不動並記錄警告，不再把設定改成無法載入。** 取自上游 `a8d5bd6`。
- **報表 CSV 的專案與模型名稱若以 `=`、`+`、`-`、`@`、tab 或換行字元開頭，會加上單引號前綴，避免在試算表中被當成公式執行。** 取自上游 `83c56f4` 的 CSV 部分。
- **`usage export` 匯出的 CSV 也防公式注入：字串欄（agent_id、session_id、project、model 等）若以 `=`、`+`、`-`、`@`、tab 或換行字元開頭，會加上單引號前綴；數值欄不動，負數維持原樣。** 上游未修，本 fork 自行補上，規則與報表 CSV 相同。

## [0.42.2] - 2026-09-24

### 修正
- **狀態列開關關著時解除安裝，現在會還原安裝前的狀態列。** 開關原本把目前的 statusLine 暫存在舊名 `usage.previousStatusLine`，解除安裝時沒取回，安裝前的設定也就沒還原。現在暫存到 `agentdeck.disabledStatusLine`（仍讀得到舊位置），解除安裝也會一併還原 Antigravity 狀態列。取自上游 `24f9ad8`。
- **離線價格表補上 Opus 5.5、gpt-6-sol 與 gpt-6-luna。** 價格快取過期時這些模型的用量原本一律算成 $0；報表表格也補上「Opus 5.5」短名。取自上游 `752d7f1`、`07439a4`。
- **Grok 花費在總紀錄檔不存在時仍會補回。** 原本 `unified.jsonl` 不存在就回傳空清單，各 session `updates.jsonl` 的花費全部遺失；紀錄沒變動時也改為沿用上次結果。取自上游 `e1844a2`、`c9f3df7`。
- **精簡模式與接續對話 hook 的備用文字與介面語系同步。** sidecar 遺失時露出的內建文字原本落後 `i18n.json`；已安裝的 hook 會在下次啟動時自動換新。取自上游 `81de184`、`2b00fdb`。
- **session 檔很多時，產生報表不再每次整份重讀。** 報表解析的檔案快取上限從 512 提高到 4096。取自上游 `c88b0ad`。

### 文件
- **README 補上 Windows 首次執行被 SmartScreen 擋下時的放行步驟。** 取自上游 PR #145。

### 變更
- **依賴宣告下限對齊實測版本。** 依賴新鮮度檢查審核 `ruff`（`>=0.16.5` → `>=0.16.8`）與 `pyinstaller`（`>=6.22.2` → `>=6.22.3`），lock 與宣告同步升級，新版對現有 208 個檔案零新增發現，閘門與測試全數通過。

## [0.42.1] - 2026-09-19

### 修正
- **換帳號後不再沿用前一個帳號的額度快取。** Claude Code 會在 `~/.claude.json` 的 `cachedUsageUtilization` 記下抓取時的 `accountUuid`。原本讀這份快取時沒有比對 `oauthAccount.accountUuid`，在 Windows 上以快取為主要來源時，切換帳號會誤讀前一個帳號的百分比。取自上游 `f435f13`。
- **Claude 設定檔支援 UTF-8 with BOM。** Windows 編輯器可能在儲存 `settings.json` 時加入 UTF-8 BOM（`\xef\xbb\xbf`），造成 `json.load()` 解析失敗。`setup_hook.py` 改採 `utf-8-sig` 讀取相容。取自上游 PR #139（`96ed3f7`）。
- **週額度警示改採雙速度門檻與餘裕要求，消除密集衝刺誤報。** 週額度原本只拿短窗（30～60 分鐘）速度外推 7 天，短時間衝刺即容易誤報。引入 `assess_weekly_quota()`，要求短窗與整週平均速度皆預測重置前耗盡（或短窗 1 小時內用完之緊急分支），且整週平均預測須早於重置時間的 80%（保留 20% 餘裕）才警示，文案同步調整。取自上游 PR #138（`d964f8d`、`d99dbbc`）。
- **啟動與日常操作不再閃黑窗。** 這個程式沒有自己的主控台，所以每次呼叫 `git`、`claude`、`clip` 或 Antigravity CLI 都會在 Windows 上彈一個黑窗——專案名稱解析、額度輪詢各算一次，累積成整段時間的干擾。17 個呼叫點裡原本只有 1 個擋住，現在全部統一由 `creation_flags()` 處理，並用 AST 掃描測試釘住新的呼叫點不會漏。取自上游 `2a1996e`。
- **狀態列 forwarder 的修正現在也會進到已安裝的副本。** 自我修復原本只換新狀態列那一份，forwarder 只有重裝才會更新。
- **系統匣提示過長不再讓面板停止更新。** Windows 的 `szTip` 上限是 128 個字元，pystray 超過就丟例外，而那個例外落在更新路徑裡——四列供應商加上本地化的視窗標題就會超過。提示現在截到 127 字元並補省略號。取自上游 `8eacc3b`。
- **狀態列的 token 數字不再出現不存在的單位。** `999,500`～`999,999` 原本會顯示 `1000k`；門檻改用實際進位點（`999,500` 進 `M`、`999,950,000` 進 `B`），並補上 `B` 這一級。`ui/tables.py` 先前已修過同類問題，這次補的是兩個狀態列腳本。取自上游 `45b27ee`。
- **精簡模式不再壓過你明確要求的詳細解說。** 每則訊息注入的提醒句補上「使用者明確要求詳細解說時以使用者為準」，開場指示也移除「允許不成句的斷句」那條——它會把解釋類回答壓成碎片。取自上游 `93b2f19`，雙語文字照本 fork 自己的措辭改寫。
- **狀態列修正現在真的會進到已安裝的副本。** `setup_hook` 是比對版號決定要不要換掉 `~/.claude` 底下那份，所以改了檔案卻沒升版號的修正等於沒發布。版號已同步升級，並加上測試釘住「常數與檔案版號必須一致」。同上游 `144ecac` 的教訓。
- **Grok 那一列的花費不再恆為 `$0.00`。** 改讀 Grok CLI 各 session 的 `updates.jsonl` 裡的 `costUsdTicks`，並把 `unified.jsonl` 滾動視窗外的舊請求補回成獨立紀錄。取自上游 `784eeb9`／`7a78e64`，以可逐字比對驗證的機械改寫移植。
- **離線價目表補上 Codex 與新 Claude 模型。** 網路價目表取不到時，`gpt-6-astra`、`gpt-5.6-terra`／`sol`／`luna`、`gpt-5.5`、`gpt-5.4-mini` 與 `claude-mythos-5-1` 的花費不再算成 0。取自上游 `47b0a64`。
- **token 顯示在四捨五入進位點不再出現 `1000.0K`／`1000.0M`。** 格式化門檻改用實際進位點，`999,950` 會顯示 `1.0M`，`999,950,000` 會顯示 `1.00B`；邊界案例已加入回歸測試。取自上游 `d665d67` 的格式化修正半部。
- **手動重建 Release 資產現在必須核對 tag 的完整 commit SHA。** `workflow_dispatch` 新增必填 SHA，checkout 也限定在 `refs/tags/<tag>`；若實際 checkout 的 commit 與輸入 SHA 不同，會在安裝依賴與建置前停止，不再讓移動或誤選的 tag 以 `--clobber` 覆蓋既有資產。

### 變更
- **系統匣的文字組裝搬到 `tray_text.py`。** `tray_icon_style` 與 `build_tooltip` 是純函式，移出 `wintray.py` 後該檔降到 1816 行，受控上限也一併調降。對使用者沒有行為差異。

### 文件
- **介紹頁的面板數量改為正確的 4 款。** 英文與繁中 metadata、功能卡和截圖區原本仍寫 10 款；現在與實際提供的 Classic、Catppuccin、彩繪玻璃、摺紙一致。

## [0.42.0] - 2026-09-01

### 新增
- **Grok CLI 第四張本機額度卡。** 讀 `~/.grok/logs/unified.jsonl` 裡 Grok CLI 自己寫下的週額度快照（`billing: fetched credits config`）與單次推理 token（`shell.turn.inference_done`），不啟動 grok、不呼叫 xAI 用量 API。來源沒有 session／burn-rate，所以這張卡只有一條週額度；單次 token 併入面板「今日」成本／用量。四張主題、Hide Sections、系統匣提示、卡片拖曳區與排序都接上。取自上游 `505336f`／`74ad95f`／`5463cd3`／`32da5ab`，並補上 `1cc5929` 的 Windows 拖曳區缺口。本機沒有 `~/.grok` 或當週快照時卡片隱藏，與 Antigravity 同一套「沒資料就不佔位」契約。
- **依賴新鮮度排程檢查**：`tools/check_dependency_freshness.py` 把 `pyproject.toml` 宣告的每一筆直接依賴（runtime、extras、dependency groups、build backend）拿去對 PyPI 現行版本，`.github/workflows/dependency-freshness.yml` 每月 1 日 11:00（Asia/Taipei）跑一次，需要處理時開／更新單一提醒 issue，全部最新就把它關掉。Dependabot 看的是 lock 的移動，看不到悄悄落後的宣告下限——首次執行就抓到 pillow、pywebview、pyinstaller、ruff、mypy 五筆下限已落後 PyPI。腳本不改任何檔案，也不看已安裝環境，只比對宣告；版本比較採宣告精度——`>=5.4` 只比到 minor，5.4.1 不會變成每月的假警報。契約測試見 `tests/test_dependency_freshness.py`。

### 修正
- **精簡模式的每則提醒 hook 裝好之後就再也不會更新。** `_self_heal_terse_reminder()` 只檢查 script 或 UserPromptSubmit 設定「在不在」，兩者都在就直接返回——已安裝但過期的那份永遠不會被換掉，使用者升級 agentdeck 也拿不到新版提醒詞。同一支 `session_hooks.py` 裡另外三個 hook（SessionStart terse、Codex terse、resume）本來就會比對版本，`usage_terse_reminder.py` 也早有 `__version__`，只是沒人拿來比。新增 `TERSE_REMINDER_HOOK_VERSION` 與 `_installed_terse_reminder_version()`，缺件的還原路徑不變，多一條「在但過期就重裝」並記 `update_terse_reminder_hook`。取自上游 `1ec6fe4`。
- **精簡模式指令自相矛盾，同一段話既要求開場白帶 🐾 又禁止表情符號。** 另一處把「旁白工具呼叫」一竿子禁掉，跟「開工具前先說一句要做什麼」的常見用法打架。兩句都改寫：表情符號限縮成「除了開頭那句招呼，內文不放」，工具部分改成不要複述工具名稱或呼叫過程、但開工具前說明一句是可以的。**兩份副本一起改**——`usage_terse_mode.py` 的 `_DEFAULT_INSTRUCTION` 只是退路，真正送進模型的是 `i18n.json` 的 `terse_mode_instruction`（由 `_write_terse_sidecar()` 寫進 `~/.claude/agentdeck-terse-prompt.json`，`_load_instruction()` 優先讀它）。`TERSE_HOOK_VERSION` 推到 1.1，讓已經開著精簡模式的使用者在下次自我修復時拿到修好的文字。取自上游 `4222250` 的 prompt 半部；同一筆的語言偵測半部不適用，本 fork 的 `_detect_lang()` 早已回退 `_windows_system_lang()`，沒有預設落到英文的問題。
- **Windows 打包腳本現在會斷言 exe 封存裡真的有 `wintray` 與 `tui`。** 上游 v0.29.34–36 把模組搬進套件後 hidden-import 沒跟上，打出來的 exe 檔案在、一啟動就 `ModuleNotFoundError`，既有 `Test-Path` 照樣綠燈。本 fork 仍用頂層 `wintray.py`／`tui.py`，不能照抄 `wintray.app`／`tui.app`；移植的是 `c1b8d80` 的 archive_viewer 斷言，模組名用本 fork 的。`82895b6` 那筆 bug 在此 fork 不存在，略過。
- **測試會讀到操作者本機的真實用量資料。** `test_report_today_uses_codex_token_count_deltas` 斷言 65 tokens，在實際跑 agentdeck 的機器上讀到 **21,786,335**——它只改了 `SESSIONS_DIR`，但 `codex_loader` 還有 `ARCHIVED_SESSIONS_DIR`，而且 `_seed_caches_from_disk()` 會先把 `~/.agentdeck/codex_jsonl_cache.json` 的真實條目載回來。CI 一直是綠的：全新 runner 沒有 `~/.agentdeck`、也沒有 `~/.codex`。`tests/conftest.py` 新增 autouse fixture，把 providers 與 adapters 的每一個來源目錄與磁碟快取（含 adapters 在 import 期就抓死的常數）指向 per-test 暫存目錄並重置 seeded 旗標，漏掉就是空的、不會是別人的資料；`tests/test_operator_data_isolation.py` 逐一釘住這些常數，日後新增一個沒被隔離的路徑會紅燈。
- **JSONL 單行沒有長度上限，一行壞資料就能把整個行程吃掉。** session log 是別的程式寫的，不是可信輸入；原本每個讀取點都是 `readline()` 讀到底，一行有多長就配置多少記憶體。新增 `jsonl_limits`（上限 64 MiB，依上游實測本機最大單行 23 MB 訂定），超長的行改為排空並記一筆 warning 後跳過，其餘的行照常解析。同時 `json.loads` 遇到深層巢狀會丟 `RecursionError` 而非 `JSONDecodeError`，四個解析點原本只捕捉後者，一行巢狀炸彈就讓整份記錄讀不到——一併補上。取自上游 `2588cc0`。
  本 fork 多做一件事：`history_loader` 與 `codex_loader` 的增量快取會對「已確認前綴」做滾動雜湊，下次執行時從 offset 0 重算驗證。直接照抄上游的寫法會在跳過超長行時推進 confirmed offset 卻沒把跳過的位元組餵進雜湊，於是儲存的 digest 與檔案永遠對不起來——解析結果仍正確，但增量路徑會靜默退化成每次全量重解。`read_bounded_jsonl_line` 因此多一個 `on_skipped_bytes` 參數，由這兩個呼叫點傳入 `digest.update`；`test_skipped_oversized_line_keeps_the_incremental_cache_usable` 就是為此而寫（拿掉該參數即紅燈）。
- **只使用 Claude Desktop 時，Claude Code 用量與重置資訊會跟著本機歷史更新。** Desktop 以 stream-json 執行 Claude Code，不會刷新終端專用的 statusLine hook；agentdeck 因而曾一直重播舊的 `agentdeck-status.json`。現在會讀 Desktop 持續寫入的本機 `plan-usage-history.json`，顯示資料來源與更新時間，並從同一組織的用量下降事件推估 5 小時／7 天視窗；推估值以 `約` 明確標示，沒有足夠證據時仍顯示 `--`。忙碌中的手動重整會合併成一次尾隨刷新，不再直接丟棄；全程不呼叫 Anthropic usage API。
- **同步上游的正確性與安全修正。** Hook 擁有權改用完整腳本檔名判斷，不再把 `agentdeck-statusline-pro.py` 或備份檔誤認為可覆寫的 agentdeck hook；HTML 報告的專案圓餅會把未列出的 token 計入「其他」，月份標籤不再因間距碰撞漏月，未完成週也不再拿來做週增減比較；Antigravity statusline 不再重複顯示模型名稱中的 reasoning effort。
- **分享報告勾了「遮罩專案名稱」，匯出的 HTML 仍夾帶全部真實專案名。** `downloadHtml` 序列化整份 DOM，而未遮罩的 CSV 是報告 script 裡的一個常數——它跟著「已遮罩」的檔案一起送出去，收檔者按報告內建的 CSV 下載鈕就能取回真實專案路徑。兩份資料改放進各自的 `application/json` 節點，遮罩匯出時直接移除未遮罩那個，JS 端 fallback 到遮罩版。
- **圓餅圖圖例與 insights 句子裡的專案名遮不到。** 圖例是 `.lg-name`、insights 是句中的一個詞，兩者都不在 `.name` 選擇器涵蓋範圍。改為在渲染時標上**排名**（`data-mask-index`）——不是名稱：把真名放進屬性，一樣會跟著匯出檔外流。表格、圖例與 insights 現在對同一個專案給同一個編號。
- **系統匣提示文字與面板對不上。** `build_tooltip` 顯示 `100 - 已用%`，面板顯示已用%；同一個問題，滑過圖示與打開面板得到兩個數字。另補上一直缺席的 Antigravity 段落，並把 Claude 的 Session／Weekly 併成一行，與 Codex 一致；`hide_claude` 開啟時 tooltip 不再把 Claude 放回來。

### 變更
- **`ruff` 下限 0.16.4 → 0.16.5**，lock 一起升。依賴新鮮度檢查的唯一一筆 REVIEW UPDATE；新版對現有 200 個檔案零新增發現，`dev_check.ps1` 全綠（1537 passed）。
- **精簡模式現在也要求白話，不只要求短。** 原本的指令只說「短」，回覆就靠塞術語變短——短而難懂。新增三條可檢查的要求：挑最口語的說法（「先存檔」不要「先持久化」）、非用不可的技術詞第一次出現補十個字以內的白話解釋、收尾就講做了什麼／成功沒／下一步。每則都送的提醒 hook 只多「用白話」三個字，逐則節省不受影響。取自上游 `ec89500`。
- **依賴宣告下限對齊實測版本。** 首次依賴新鮮度檢查抓到五筆落後，分成兩種性質：`pillow`（宣告 `>=11.0.0`，lock 早就跑在 12.3.0）與 `pywebview`（宣告 `>=5.4`，lock 是 6.2.1）是**宣告落後於現實**，不是沒升級——改成 `>=12.3` 與 `>=6.2`，讓宣告說的就是實際測過的版本。`ruff` 0.16.0→0.16.4、`mypy` 2.3.0→2.3.1、`pyinstaller` 6.21.0→6.22.2 則是真的舊，連 lock 一起升。新版 ruff 與 mypy 對現有 189 個檔案零新增發現，`dev_check.ps1` 全綠（1446 passed）。

## [0.41.5] - 2026-08-18

### 修正
- **停手後速率不會自然衰減，一路卡在高負載**:burn rate 的分母原本是「最後一筆減第一筆記錄」的跨度，不含最後一筆之後的閒置時間。本機重現:密集操作 10 分鐘（56,100 tokens）後停手 40 分鐘,舊算法仍讀 5,610 tokens/min（**Active**）,真實速率只有 1,122（Normal）——而且會一路卡著,直到記錄滑出 1 小時窗才恢復。改成從「現在」起算。
  - 既有測試原本沒固定「現在」,隱含依賴舊分母;已補上凍結時間點維持它們原本要測的語意。另加兩條測試,把**同一份資料**在「進行中」與「停手 40 分鐘後」的兩種答案一起釘住——只擋一邊的話,修正會退化成「永遠不報高負載」。
- **摺紙面板的重置時間落在右下摺角上幾乎看不見**:`.reset` 的字色與摺角最深處實算 **WCAG 對比 1.63**（AA 小字要 4.5）。改用深色字加三層淺色光暈,實算 **12.11**,疊在什麼底色上都讀得到。

### 變更
- **補上面板定義的一致性閘門**:面板 id、i18n key、HTML 檔名與初始高度都在單一來源 `panels/registry.py`,但它驗不了自己的一件事——**檔名是否還指向存在的檔案**。新增三道測試:高度涵蓋擴到人才市場、登記的 HTML 檔必須存在、不得有指向已移除面板的孤兒高度（v0.40.0 移除九張主題正是這種風險）。

## [0.41.4] - 2026-08-14

### 安全性
- **更新提示的網址不再可能指向本 repo 以外的地方**:`update_checker` 原本只驗 `https://`,實測放行了 `https://evil.example.com/phish` 與 look-alike 網域 `https://github.com.evil.example/SanHsien/agentdeck`。那個網址**會顯示在更新對話框裡**當作可信來源,使用者按「開啟」就會被 `webbrowser.open()` 帶走。
  - 端點是硬編碼的本 repo API,前綴完全已知,收緊成 `RELEASE_URL_PREFIX` 後四種攻擊路徑全部擋下。
  - 這個洞之所以沒被任何測試看到:守門的測試用正則只抓**字面**字串,而這個網址是變數。已補一條測試盯住非字面的 `webbrowser.open` 呼叫——新增一個就必須連同它的驗證一起交代。
  - 既有測試用的 `https://example.test/release` 是那個端點現實中不可能回傳的形狀,正是它掩護了「只驗 scheme」。已改成真實形狀。
- **選單連結守門改為檢查全部網址**:原本先用「網址含 github.com」篩過再檢查,等於指向其他任何地方的連結完全不受檢查——豁免了最該被反對的那些。（這也是 CodeQL `py/incomplete-url-substring-sanitization` 抱怨的同一個根因。）
- **CI 的 action 全部釘到 commit SHA**:`upstream-check.yml` 是最後一個漏釘的,改用其他 workflow 已在用的同一個 checkout SHA。

## [0.41.3] - 2026-08-14

### 修正
- **警示抑制先前收不掉警示（本專案上一版自己造成的回歸）**:改讀 `components.json` 之後,payload 頂層不再有 `incidents`,「所有事件停在 monitoring 超過 4 小時就收警示」那條永遠進不去,只剩 24 小時的兜底,警示會多掛約 20 小時。實測頂層鍵確認:`components.json` 只有 `['components']`。
  - Codex 側則是**本來就壞的**:OpenAI 的 `summary.json` 頂層是 `['components','page','status']`,從來就沒有 `incidents`——那條抑制在 Codex 上從未生效過。
  - 只在該次走網路、且元件已判定異常時才多打一次事件端點;元件全部正常時維持單一請求。端點選 `incidents.json` 而非看起來更對的 `incidents/unresolved.json`——後者 OpenAI 回 **404**（實測）。
  - 測試替身一併改成照現實把 payload 拆成兩個端點。原本一個 payload 供兩用,正是這個回歸能溜過去而沒有任何測試變紅的原因。
- **路徑含 `&` 之類字元時,hook 指令會被殼層從中間切斷**:`list2cmdline` 只為空格與引號加引號,所以 `C:/Users/R&D/...` 原樣輸出。實測三種殼層全掛（cmd.exe rc=1、Git Bash rc=127、PowerShell rc=1）,加雙引號後三種全部 rc=0。
  - 這條路徑被**所有** hook 共用（statusLine、forwarder、resume、terse、Antigravity）,而唯一的症狀是狀態列安靜地不出現。一個叫「R&D」的帳號或公司資料夾就足以觸發。

### 變更
- **離線價目表補上核對日期**:表寫死且無版本資訊,廠商調價後會**無聲算錯成本**,而且沒有任何東西能說出這張表有多舊。新增 `FALLBACK_PRICING_AS_OF`,並把 `calculate_cost()` 裡裸露的 1.25／0.1 抽成具名常數（那是 Anthropic 的比例,對其他供應商不保證正確）。

### 文件
- **上游 57 筆 commit 逐筆審完並記錄**:16 筆 merge commit 不帶獨立變更,其餘 41 筆全數在 [`docs/UPSTREAM.md`](docs/UPSTREAM.md) 的 Skipped 表留下決定與理由。明確列為後續功能的有 7 項:工作列進度條、Action Center 通知、Per-Monitor-v2 DPI manifest、檔案事件驅動刷新、系統強調色、SLSA/SBOM、`usage status` 子指令。

## [0.41.2] - 2026-08-14

### 修正
- **面板尺寸與位置改由 UI 執行緒統一處理**:pywebview 把每一則 JS 訊息都丟到新的工作執行緒上跑（`js_bridge_call` 裡是 `Thread(target=_call).start()`）,而它的 `resize()`／`move()` 會直接讀 WinForms 的 `Location`／`Width`／`Handle` 再呼叫 `SetWindowPos`,中間沒有任何跨執行緒封送。面板持續回報自己的高度走的就是這條路,等於視窗幾何整天被任意執行緒讀寫。
  - WinForms 只在**接了偵錯器**時才會對跨執行緒存取拋例外,平常是未定義行為——不會報錯、不會留 log,只是偶爾尺寸不對或移動沒生效,正是那種「重現不出來」的災情。
  - 現在幾何變更一律排進佇列、由 `BeginInvoke` 丟回 UI 執行緒執行,關閉後一律 no-op。在真實 WinForms 視窗上實測確認:工作執行緒上 `InvokeRequired` 是 True、進到 mutation 裡是 False,resize 確實生效（444×333 邏輯 → 999×749 實體,225% 縮放）。
  - 實測時另外發現 pywebview 自己的 `loaded` 事件**也不在 UI 執行緒上**,所以 `on_loaded()` 的重新定位原本是同一個 bug 的第二個現場,一併涵蓋。
- **Codex 額度不再每次刷新都重掃一次 `~/.codex`**:`codex_rows()` 拿不到掃描結果時會自己遞迴列舉所有 jsonl,控制器接著又掃第二次。本機 54 個 session 檔實測:冷啟動 237 ms 對 142 ms。

- **Codex 服務狀態橫幅先前一直是 unknown**:狀態改讀 `components.json`。OpenAI 的 `summary.json` 只回傳前 25 個 component,實際有 34 個,`Codex API` 排在第 27——查不到,而「元件不存在」與「元件正常」對呼叫端長得一模一樣,所以沒有任何東西會報錯。Claude 端一併改用同一個端點。
  - 另加一條**直接打真實 feed** 的測試。既有測試全部餵手寫 payload,這正是白名單能與供應商悄悄脫節的原因。feed 連不上時 skip——別人的故障不該讓我們的 CI 紅燈。
- **中文系統從 Git Bash 啟動會變成英文介面**:Git Bash 與 MSYS 會塞一個 `LANG=en_US.UTF-8` 進環境變數,那是殼層的設定、不是使用者的,卻蓋過了系統 UI 語言。本機重現:系統是 zh-TW,`detect_lang()` 回 `en`。現在只認 `AGENTDECK_LANG` 與 `TT_LANG` 兩個明確覆寫,其餘交給系統設定。
  - 語言判斷在五個獨立 hook 腳本裡各有一份複製(它們必須能在沒有本專案任何 import 的系統 Python 上執行),漏改一份就是「app 與 hook 講不同語言」。已加掃描測試釘住六個檔案。
- **沒有 Python 時安裝 hook 會靜靜裝出一條跑不起來的指令**:找不到可用直譯器時原本回傳字面上的 `python`,Claude Code 顯示空白狀態列、不報錯,兩端都看不出問題。現在安裝時直接說明原因並中止。
  - 只在**安裝進入點**檢查。`is_*_setup()` 這類述詞會呼叫同一條路徑,若也拋例外,沒裝 Python 的機器連選單都開不出來——使用者反而讀不到那句叫他裝 Python 的訊息。

## [0.41.0] - 2026-08-13

### 新增
- **Antigravity CLI 也有狀態列了**:面板上原本的「終端」開關現在同時控制 Claude Code 與 Antigravity 兩邊,不另外加按鈕。狀態列顯示 5 小時與本週配額、對話窗用量與模型,**完全不連網**——資料是 agy 自己從 stdin 餵進來的。
  - 動手前先驗證平台支援:`agy.exe` 內含 `"statusLine"` 等字串,設定檔在 Windows 上是同一個路徑。**上游把 `/usr/bin/python3` 寫死**,在 Windows 上會裝出一條永遠跑不起來的指令,改用與 Claude hook 相同的直譯器解析。
  - 移除時**刻意不刪腳本檔**:Antigravity 只在啟動時讀一次設定,刪檔會跟正在啟動的 CLI 搶時間,中獎的視窗整個生命週期都掛著錯誤。

### 變更
- **Codex 狀態列加上 git 分支與已用 token**:段位從 5 個增為 7 個。改設定前先讀安裝的 codex-cli 執行檔,確認七個段位識別字全部存在——不被支援的段位會安靜地少一塊,不會報錯。
  - 一併移植**升級安全機制**:原本的安裝流程會把「我們自己上一版寫進去的設定」當成使用者的原始設定備份起來,之後移除時就還原出一個他從沒選過的狀態列,而且蓋掉他真正設定的唯一副本。現在程式認得自己過去的輸出,就地升級、不動既有備份。已安裝的使用者會在下次啟動時自動升級。

### 文件
- 新增 [`docs/SIGNING.zh-TW.md`](docs/SIGNING.zh-TW.md):Windows 執行檔的 SignPath 程式碼簽章申請與接線步驟。步驟 1～3 需維護者本人向 SignPath Foundation 申請（人工審核、要具名自然人）,4～5 是 repo 內的改動。

## [0.40.1] - 2026-08-13

### 修正
- **一則大訊息會讓「還能撐多久」的預估直接崩掉**:預估原本逐間隔算速率再用 EMA 合併,最新那一段永遠佔一半權重、且不隨間隔長短加權。Claude 的百分比是階梯式跳動,一則大訊息落在短輪詢間隔就產生極大的瞬時速率。**實測**:穩定 0.5%/分鐘燒十分鐘後,一則訊息在 5 秒內加 7%,預估從 32 分鐘掉到 **0.9 分鐘**——面板會對你大喊「不到一分鐘就用完」。改用窗口平均斜率。修完同一組資料是 28 分鐘,而真正在加速的燃燒仍然會提早警告(實測 10 分鐘)。（移植自上游 `4eb0e5e`）

### 變更
- **執行檔補上版本資訊**:先前 `agentdeck.exe` 完全沒有版本資源,Windows 的「檔案內容」分頁一片空白,拿到一個下載來的 exe 無法在不執行它的情況下辨識版本。版本號直接取自 `pyproject.toml`,不另開第二個來源。（概念來自上游 `07812bb`;SignPath 簽章本身未採用——需要維護者自行申請 OSS 方案,且上游自陳該流程尚未在 CI 實跑過。）

## [0.40.0] - 2026-08-12

### 變更
- **面板改用共用行為核心,主題只剩外觀**:九張舊主題共 11,263 行,其中 3,675 行是 `<script>`,彼此相似度 **89–96%**——每張主題真正獨特的只有 CSS,另外約 350 行邏輯是抄的。這個成本一再現形:移除最小化按鈕、拖曳區、`data-i18n` 契約,每一項都要改九次;而 World Cup 面板完全沒有 Antigravity 欄位,一路出貨到有人 grep 才發現。現在行為集中在 `panel_core.js`,面板只帶自己的 CSS 與少量 hook。
- **主題改為 4 款**:Classic(預設)、**Catppuccin**(含 Latte／Frappé／Macchiato／Mocha 四款配色,系統匣可切換)、**彩繪玻璃**、**摺紙**。舊的九張移除。移植前逐一確認三張新主題都完整支援 Antigravity(19／13／17 處),不會重演 World Cup 那種少一整個來源的情況。
  - 原本用舊主題的人會自動回到預設,不需要任何操作。

### 修正
- **面板塞不下時改為捲動,不再裁掉內容**:新面板把 `html, body` 釘在 `100vh; overflow: hidden`,在比面板矮的螢幕上每張卡會被壓縮並裁掉自己的最後一列——而 `overflow: hidden` 表示被裁掉的部分**沒有任何辦法看到**。實測對照:舊面板不裁,四張新面板全部裁。現在超出的部分可以捲動。
- **視窗下緣不再壓到工作列**:高度上限原本先套用工作區、**之後才加上標題列高度**,於是外框剛好比工作區高出一整條標題列。改成先扣再取上限,並以外框高度夾邊界。
- **首次開啟改為錨定螢幕上緣**:面板是比工作區還高的長條,錨在下緣會把它推出螢幕,也讓要抓的標題列位置隨主題高度浮動。左右仍跟著工作列的位置走。實測(邏輯像素):視窗 `(1315, 12, 1695, 900)`、工作區 `(0, 0, 1707, 912)`。

## [0.39.4] - 2026-08-12

### 修正
- **一段肥的系統提示詞會讓燃燒速率誤判為 Heavy**：速率是用「總 token ÷ 時間跨度」算的,而跨度下限只有 1 分鐘,所以極短時間內的單一 `cache_creation` 會被除成看起來持續很兇的速率。**實測**:兩則訊息相隔 30 秒、其中一則 20,000 cache_creation,就被判成 Heavy,動畫照 Heavy 跑。

  下限改為對齊本專案自己的預測門檻（`burn_rate.MIN_FORECAST_SPAN_SECONDS`,5 分鐘）,而不是另寫一個數字——兩處對「多短算太短」若各有一個答案,遲早會漂開。同一組資料現在判為 Active;而連續 20 分鐘的真實重度燃燒**仍然是 Heavy**（只會壓低不會誤放的修正,跟拿掉功能沒兩樣）。（概念來自上游 `d92f683`）

### 維護
- 上游審視推進至 `49a0dfa`。**本 fork 與上游的面板架構已經分家**:上游把九張面板改用共用核心之後,連 `classic.html` 都不再定義 `window.usageApplyState`,而本 fork 九張面板都還定義它。因此上游此後的每一張新主題（Catppuccin、彩繪玻璃、摺紙）都不能直接複製——照抄會得到一張畫得出來、但永遠收不到額度資料也不回報高度的主題。三張合併為同一項後續工作,理由記在 `docs/UPSTREAM.md`。

## [0.39.3] - 2026-08-10

### 修正
- **「關於」對話框關不掉**：它以「無擁有者」的方式從背景執行緒開啟,所以 Windows 從不給它焦點,它會開在你正在看的視窗**後面**——按下「關於」看起來像什麼都沒發生。於是你再按一次,而**每按一次就多疊一個對話框**:實測連按三次就有三個,每一個都要各自關掉,這才是「關不掉」的真相。

  現在對話框由面板視窗擁有,並帶 `MB_SETFOREGROUND | MB_TOPMOST`——它會蓋在置頂的面板之上,而且面板在它開著時會變灰,一眼就看得出要先處理它。同時**同一時間只允許一個原生對話框**。實機驗證:連按三次現在只有一個;對話框的擁有者確實是面板、面板在它開著時被停用、關閉後恢復。

  另外「關於」不再擋住面板的 JS 橋接執行緒,面板在對話框開著時不會僵住。

### 維護
- 原生對話框的處理抽成 `win_modal.py`,讓 `wintray.py` 回到 1900 行上限之內(而不是抬高上限)。鎖是行程層級而非每個物件一把——只有一套 UI、一個使用者,第二個 modal 從來都不是正確答案。

## [0.39.2] - 2026-08-10

### 修正
- **設過 `CODEX_HOME` 的人看到的是一張空白 Codex 卡**：第二個帳號、容器化的 Codex——本程式有 11 處把路徑寫死成 `~/.codex`，那些設定下讀不到任何東西，而且**不會報錯**:「Codex 沒有用量」和「我們找錯地方」在畫面上長得一模一樣。全部改走新的 `codex_paths.codex_home()`。（移植自上游 `ab03f92`）路徑常數在啟動時決定，所以改了環境變數要重開程式才生效。

### 維護
- **發版流程新增版號守門**：打錯 tag（版號變舊、或重切一個已被取代的版本）原本會一路建置到底，唯一的症狀出現在使用者端——更新檢查比對版號後，安靜地判定「沒有新版可裝」。現在版號不是嚴格遞增就在建置前擋下。（概念來自上游 `45397d8`，但**沒有照抄**:上游的比較集合包含正在發的那個 tag，而本專案是先建立 release 再由 tag 觸發流程，照抄會擋掉每一次發版。）
- 上游審視推進至 v0.29.23。`codex_otel.trace_safe` 這條舊格式查詢路徑的說明已寫進 `CLAUDE.md`——並且是**自行量測驗證**的:本機 35,250 筆紀錄中它只佔 47 筆，全部集中在 2026-08-05 的 52 分鐘視窗內，而該表至今仍在寫入。共用面板核心與兩張新面板列為後續獨立工作，其餘不採用理由逐列記在 `docs/UPSTREAM.md`。

## [0.39.1] - 2026-08-10

### 修正
- **兩個行程同時編輯設定檔會掉紀錄，在 Windows 上還會直接出錯**：自我修復紀錄的寫入是「讀取 → 修改 → 存回」，而每一次存回本身都是原子的——**這正是問題看不見的原因**:檔案永遠不會壞，後寫的人只是把他讀到的舊副本寫回去，先寫的那筆就這樣消失。新增 `settings_lock.py`（POSIX 用 `fcntl`，Windows 用 `msvcrt`）把整段包起來，鎖檔獨立於狀態列那把，不必排在每分鐘數次的刷新後面。（移植自上游 `e16c5c0`）

  實測（四個真實行程各寫五筆）:**有鎖保留 20/20，無鎖只剩 5/20**。無鎖那組還會噴 `PermissionError: [WinError 5]`——Windows 上另一個行程開著目標檔時 `os.replace` 會失敗，所以同一個 bug 在本平台比上游描述的更嚴重。

## [0.39.0] - 2026-08-10

### 修正
- **AI 人才市場每次打開都說「元件尚未安裝」**：角色名冊只在「當前面板是人才市場」時才會被讀取，但切換面板後頁面是用**上一個面板建立的狀態**初始化的。於是內容永遠要等下一次背景輪詢（最多 60 秒）才出現——對使用者而言，這和功能壞掉沒有區別。現在開啟時會強制重建狀態。
- **卡片排序在新增額度來源時會被整組丟掉**：驗證原本要求存檔的排序長度剛好等於預設值，所以日後多一張額度卡，**每位既有使用者自己排的順序都會被判定無效、悄悄還原成預設**，而且沒有任何說明。改成只擋重複／未知 id，缺的卡片自動補到最後。（概念來自上游 `1ac8961`）
- **設定檔若是符號連結，寫入會把連結換成普通檔**：`os.replace` 換的是目錄項目，所以把 `~/.claude/settings.json` 放在 dotfiles repo 再連結過來的人，會發現它悄悄脫離了原本的 repo。現在先解析真實路徑再寫。（移植自上游 `e16c5c0`）
- **面板高度表停在舊值**：這張表是 WebView 回報真實高度**之前**的開場尺寸，值不對就會在每次開啟時看到一次跳動。數字**不是抄上游的**（那是 macOS 校正值，不同引擎畫的不同面板），而是實際量測本 fork 自己的面板：Windows 11、225% DPI、攔截 clamp 之前的原始回報值。

### 變更
- **AI 人才市場移出「面板」清單，改為系統匣選單的獨立項目**：它顯示的是角色卡與安裝按鈕，完全沒有額度資訊——列在主題清單裡讓那份清單謊稱自己提供的東西，也讓人可能因為「挑個外觀」而卡在裡面。它**刻意不會被記成開機面板**：開機開進人才市場，會蓋掉這個程式存在的理由。
- **移除 World Cup 2026 主題**：`world_cup.html` 完全沒有 Antigravity 的欄位，而其他九張額度面板各有 24–33 處——用那個主題的人會靜靜少掉一整個來源，畫面上沒有任何提示。上游同樣沒有、也未修正。它另外還把 `USAGE 2026` 寫死在 HTML 裡。視覺主題因此從 10 款變為 9 款。

### 維護
- **修掉 v0.38.0 留下的測試定時炸彈**：`tests/test_autoresume_wiring.py` 把基準時間寫死成 `2026-08-09 10:00 UTC`，而 `tick()` 讀的是真實時鐘。寫的當天全綠，隔一天就自己變紅、程式一行沒改。改為相對於真實時鐘取基準。
- 面板註冊表搬進 `panels/registry.py`，讓 `wintray.py` 回到 1900 行上限之內（而不是抬高上限）；`wintray` 明確 re-export，既有 import 位置不變。
- 上游審視推進至 v0.29.21；`e16c5c0` 只採用一部分，self-heal log 的跨行程鎖尚未做（Windows 沒有 `flock`，需要另抽共用鎖模組），理由與其餘六筆不採用逐列記在 `docs/UPSTREAM.md`。

## [0.38.0] - 2026-08-09

### 新增
- **額度重置後自動續跑（預設關閉）**：5 小時額度用完時工作就停在那裡，直到視窗換過去。開啟後，agentdeck 會在額度回來時自動把上次的工作接回去跑，跑完用系統通知回報。在偏好設定檔加 `"auto_resume": true` 啟用；可調 `auto_resume_trigger_pct`（預設 95，低於此值視為沒被卡住、不排程）、`auto_resume_weekly_ceiling_pct`（預設 85）、`auto_resume_lead_seconds`（預設 180）。
  - **為什麼用 Windows 排程而不是程式內的計時器**：機器休眠時程式內的計時器跟著凍結，而「整夜沒人在」正是這功能存在的理由。排程任務帶 `StartWhenAvailable`，錯過觸發時間會在喚醒後補跑。
  - **為什麼看絕對時間而不是等百分比掉下來**：狀態檔只在 Claude Code 刷新狀態列時才會被寫入，機器一閒下來數字就凍住。`resets_at` 是絕對時間戳，就算快照過期也仍然有效，所以排程是照它算的，不是靠偵測數字變化。
  - **週額度閘門**：續跑在 5 小時視窗重置時觸發，但花的是同一份 7 天額度。7 天用量達 `auto_resume_weekly_ceiling_pct` 時不排程，避免一個晚上把接下來幾天的額度用光。
  - 續跑用 `claude -p`（非互動）而非 `claude --resume`：排程任務沒有終端機，互動模式會卡住不動。上次工作的線索（最近的請求、commit、未完成待辦）由既有的 session resume 抽取邏輯生成，兩者不會對「工作停在哪」有不同說法。
  - 續跑指令要求跳過破壞性與不可逆操作、線索不足就停下說明，不自行擴大範圍。

## [0.37.6] - 2026-08-08

### 修正
- **兩則錯誤訊息叫你去跑一個你沒有的指令**：狀態列失效與找不到狀態檔時，訊息寫著「請執行 `python3 main.py --setup`」——但你跑的是 `agentdeck.exe`，而且面板上本來就有「設定狀態列」按鈕。改為指向那顆按鈕。這和 v0.37.1 修掉的 `usage setup` 是同一類錯誤，當時漏了這兩則。
- **人才市場的空狀態提示叫你「重新打包 .app」**：`.app` 是 macOS 產物，本程式只有 Windows；同一句話還用了「角色市集」這個 UI 別處都不用的舊術語（其餘 `talent_*` 全部寫「人才市場」）。

### 安全性
- **`SECURITY.md` 現在列出全部對外連線**：端點、觸發時機、以及對應的常數名（`service_status.CACHE_TTL_SECONDS`、`pricing.CACHE_TTL_DAYS`、`update_gate.AUTO_CHECK_TTL_SECONDS`）。時機是從程式碼讀出來的，不是抄來的。同時說明每個回應都有 `MAX_RESPONSE_BYTES` 上限、憑證存取是唯讀且僅限 Antigravity 使用者，以及 `tools/check_upstream_updates.py` 是維護者 CI 工具、不隨程式散布。
- **說明原始碼裡那個 `GOCSPX-` 常數為什麼不是外洩憑證**：依 RFC 8252，安裝在使用者電腦上的應用程式無法保密 client secret，這是 public client、不構成安全邊界。會被祕密掃描器誤判為漏洞的東西，理由必須跟著程式一起出貨。

### 維護
- **新增 `tests/test_security_disclosure.py`**：「這是本程式連線的全部端點」只有在有東西強制它為真時才值得寫。這道閘門從程式碼讀出網址，要求每一個都出現在雙語 SECURITY 裡；排除項比對 host+path 而非只比 host，所以 `api.openai.com/auth`（JWT claim 的鍵名）不會順便赦免整個 host。
- **補上 `providers/agy_disk_cache.py` 的 10 條測試**——三個磁碟快取裡唯一沒被測到的。它整份契約就是「遇到任何錯誤都安靜復原」，正是最會藏壞掉的形狀:徹底失效看起來會跟冷啟動一模一樣，代價只是每次啟動重新解析，沒有任何訊號。
- 上游審視推進至 tip `6a498ea`（含 v0.29.19），`last_reviewed` 與 `last_merged` 重新對齊；不採用的八筆逐列記在 `docs/UPSTREAM.md`。

## [0.37.5] - 2026-08-08

### 安全性
- **惡意 repo 可以竄改狀態列**：`.git/HEAD` 裡 ref 名稱之後全是攻擊者可控文字，寫入 `\x1b[2K\r` 就能清掉整行狀態列、印出偽造的配額讀數。門檻只是「解開一包 repo、cd 進去、開 Claude Code」，**不需要事先取得任何執行權**。新增 stdlib-only 的 `safe_text()` 過濾四個外部字串點（目錄名、分支名、模型名、更新版本號）。它只濾控制字元、不動內容——修完偽造文字仍在，但變成分支欄位裡的惰性純文字:repo 可以有奇怪的分支名，不可以驅動終端機。
- **更新網址未驗證 scheme 就交給瀏覽器開啟**：`javascript:` 值可以組進 release 資料裡。現在只接受 `https://`。這條在本 fork 特別要緊——v0.37.3 才剛把這個網址放到更新對話框最顯眼的位置。
- **五處網路讀取沒有上限**：`urlopen().read()` 不帶參數就是對方送多少收多少。`pricing`、`service_status`、`update_checker`、`providers/agy_quota_probe` 與 `tools/check_upstream_updates` 全部改為讀「上限+1」後拒絕。
- **AI 圓桌逐字稿的目錄權限**：逐字稿含完整對話與專案路徑。目錄改以 `mode=0o700` 建立、檔案 `0o600`。這在 Windows 上**不是裝飾**:實測 CPython 3.13 會把 mode 轉成真正的 DACL——不帶 mode 建立的目錄會繼承 `BUILTIN\Users:(RX)`，帶 mode 的不會。
- **發版流程的 shell 插值**：`release.yml` 有三處 `${{ }}` 直接插進 `run:`，其中 `inputs.tag` 在 `workflow_dispatch` 時是觸發者輸入的任意字串，而同一個 job 帶著寫入權杖。全改走 `env:` 中介。
- **遮蔽名單補 `COOKIE`／`PRIVATE`／`PAT`**：`PAT` 用 `(?!H)` 排除 `PATH`——直接加會把 PATH 的值從所有錯誤訊息裡整段遮掉，而會摧毀診斷資訊的過濾器最後會被關掉，不會被調整。

（以上移植自上游 `537e56f`，每一項都先在本機重現才動手。）

### 修正
- **`pricing` 與 `service_status` 的 User-Agent 還是 `usage/0.9`**：既是舊程式名、又把版號凍在 0.9，而且是發送給外部服務的識別字串。v0.37.1 的品牌閘門只看 `i18n.json`，看不到這裡。

### 維護
- **四個 `FakeResponse` 測試替身的 `read()` 不收參數**，與真實 `HTTPResponse.read(amt)` 介面不符，加上讀取上限後立刻炸了 15 條測試。比真實介面寬鬆的替身，會讓真實介面上的 bug 永遠測不出來。

## [0.37.4] - 2026-08-08

### 修正
- **繁體中文介面有 52 個字串其實是簡體**：「暂无数据」「加载数据…」「消息」「会话」「时间」「项目」「总Token」「限额」——TUI、報告、面板、安裝訊息都有。本 fork 只出繁中與英文，繁中是預設語言，而這種錯誤**任何既有閘門都看不到**:鍵在、值非空、格式正確，一個寫錯字體的字串仍然是完全合法的字串。另修掉一則 CHANGELOG 內文與四處程式註解的簡體字。（移植自上游 `843505e`）
- **離線價目表的 Opus 價過期、而且完全沒有 Opus 5**：抓不到線上價目表時會退回內建表，但 `claude-opus-4-6`／`4-7` 還停在 $15/$75（實際已降到 $5/$25），`claude-haiku-4-5` 少算 20%，`claude-opus-5` **根本不在表裡**——離線時 Opus 5 的成本會安靜地算成 $0。數值不是照抄上游，是拿本機 `~/.agentdeck/pricing_cache.json`（2525 筆真實 LiteLLM 線上表）逐項核對，修完 8 個模型與線上表零差異。（概念來自上游 `c33e260`）
- 更新提醒的日期記錯:0.37.3 實際發布於 2026-08-06，而非 08-05。

### 維護
- **新增繁中字體閘門** `tests/test_i18n_traditional.py`。它是字元黑名單、不是轉換器——不可能知道「分布」該是「分佈」，但簡體專用字一出現就紅。繁簡同形字（目、置、配、段、消、加、字、周、布、余、退）刻意排除，另有一條測試守著這件事:會對正確文字誤報的檢查，最後會被關掉而不是被修好。
- **`i18n` 鍵比對新增兩條檢查**（概念移植自上游 `bc28b5a`，其 ja/ko 資料本 fork 不適用）:空字串翻譯會通過鍵比對卻上線成空白標籤；`{placeholder}` 與英文不一致會讓 `.format` 在執行期炸掉,而且只炸在使用該語言的人身上。
- 上游審視推進至 v0.29.18（`73b71d4`）；`86bde4a`、`57f207b` 與兩筆發版 chore 不採用，理由逐筆記在 `docs/UPSTREAM.md`。

## [0.37.3] - 2026-08-06

### 變更
- **更新提醒只顯示版本與下載網址**，不再整段貼出 release notes。`MessageBoxW` 沒有捲軸，整份更新說明會把這個對話框變成一面要讀完才看得到按鈕的 Markdown 牆——而那些說明就在這個對話框正要幫你開的頁面上，一鍵可達。提醒只需要回答兩件事:有什麼新版、在哪裡拿。
- 順帶移除 `ReleaseInfo.body` 與 `UPDATE_PROMPT_BODY_LIMIT`——它們存在的唯一理由就是剛剛拿掉的那段內容。

## [0.37.2] - 2026-08-05

### 修正
- **按「結束」後程式沒有真的結束**：`quit()` 是用 `destroy()` 關閉視窗的，而 `destroy()` 同樣會觸發 `closing` 事件——0.37.0 新增的「關閉即收進系統匣」處理常式把它一併取消了。結果是最糟的狀態:系統匣圖示已經停掉、視窗被隱藏，行程卻還活著，**沒有東西可以點、沒有辦法結束**，而單一實例鎖還告訴下一次啟動「已在執行中」。現在以 `stopping`（只由 `quit()` 設定）區分「使用者按了 X」與「程式要離開」。
- **從系統匣點圖示只跳出工作列按鈕，還要再點一次才顯示**：標題列的最小化會先把視窗設成 iconic，我們的處理常式接著隱藏它——於是視窗**同時是隱藏且最小化**。只呼叫 `show()` 恢復的是可見性，狀態仍是 iconic，所以只出現一顆工作列按鈕。現在 `show()` 之後接 `restore()`；順序不能反，`restore()` 對還在隱藏中的視窗不會有任何作用。

### 維護
- `on_closing` 移入 `panels/window_visibility.py`，與 `on_native_minimize` 放在一起——`wintray.py` 因此回到 1900 行上限之內，而不是把上限往上調。

## [0.37.1] - 2026-08-05

### 修正
- **訊息與對話框不再顯示舊程式名**：單一實例對話框寫著「usage 已在執行中；請點系統匣的 usage 圖示」，另外還有 9 組字串同樣殘留——狀態列未設定提示、報告頁尾與版本行、五則安裝／移除 statusLine 的訊息、TUI 標題、共存模式說明、Codex 資料延遲的說明。**英文側是重災區**：其中數則的中文早已改成 `agentdeck`，英文卻還留著舊名，等於同一句話兩種語言講的是兩個產品。狀態列提示同時修正了指令本身（`usage setup` → `agentdeck --setup`）。
- **報告頁尾與 self-heal 診斷訊息的程式名寫死在程式碼裡**：`ui/html_report.py` 與 `session_hooks.py` 直接把名稱寫進 f-string，不經 i18n，所以任何針對翻譯檔的檢查都看不到它們。

### 維護
- **新增品牌回歸閘門** `tests/test_i18n_branding.py`：去品牌化已經漏了三次，都是同一種漏法。檢查刻意收窄——產品名一律小寫，所以只有獨立的小寫 `usage` 算違規，標題大小寫的 `Usage` 是一般英文名詞；真的在講「用量」的 11 個鍵逐一列名，新增一個必須是刻意動作。另有一條測試防止白名單比它覆蓋的字串活得更久。實測會擋：注入一處舊名後閘門紅燈。

## [0.37.0] - 2026-08-04

### 變更
- **視窗改為有標題列，關閉與最小化都收進系統匣**：面板原本是無邊框視窗，只能靠自繪的 `−` 按鈕最小化，等於在系統標準之外另做一套視窗控制。現在改用一般標題列，最小化、關閉、Alt+F4 全部走同一條路——隱藏視窗、離開工作列與 Alt-Tab，系統匣圖示是唯一的回來路徑。**關閉不會結束程式**；離開程式的唯一入口是系統匣選單的「結束」，這正是單按一次 X 之所以安全的原因。
- **移除面板內的最小化按鈕**：標題列已經提供最小化，頁面內再放一顆就是同一件事的第二個控制項，而且就疊在真正的那顆下面。`minimize` 這個 JS 動作與 `minimize_window` 翻譯字串一併移除。
- **視窗停用最大化與縮放**：面板高度是依內容計算的，讓使用者拉大只會留下空白。`resizable=False` 同時移除最大化按鈕與可拖曳邊框。

### 修正
- **標題列不再吃掉面板底部**：`resize()` 設定的是**外框**尺寸，所以有邊框的視窗拿到內容高度後會正好短一個標題列，把最後幾列切掉。現在改為向即時視窗量測標題列與邊框的高度再加回去（在 225% DPI 下實測為 35 邏輯像素）；不寫死常數，因為它會隨 DPI 與使用者的標題列設定改變，而寫錯只會表現為「少了幾像素」這種無聲的錯誤。

### 修正
- **Antigravity 遇到 HTTP 429 會遵守 `Retry-After`**：支援秒數與 HTTP-date，退避上限一小時；退避期間保留舊快取，不持續重撞外部服務。
- **配額重置前最後一分鐘不再顯示「重置 0分鐘」**：改為「即將重置」，並停止顯示已無意義的燒盡警告。
- **損毀成非 UTF-8 的 preferences 與 window-keeper 狀態檔不再讓程式中斷**：依既有容錯契約視為無狀態。
- **浪費診斷的 token 估算納入 CJK 字元**：中日韓文字不再套用 ASCII 的四字元一 token 比例而被低估約四倍。

### 維護
- **上游審視推進至 v0.29.16**：完整評估 `ec24f50..33641bc` 的 36 筆 commit，移植 4 項可驗證修正、依政策自動略過 5 項純資料同步，另 27 項不採用理由逐筆記錄於 `docs/UPSTREAM.md`。

## [0.36.0] - 2026-08-04

### 變更
- **最小化改為收進系統匣,不再留在工作列**：面板的 `−` 按鈕原本呼叫 Windows 原生最小化,結果同一個視窗同時存在於系統匣與工作列——兩個入口、兩種行為,而且佔用它不需要的工作列空間。現在改為隱藏視窗,**離開工作列與 Alt-Tab**,系統匣圖示成為唯一的回來路徑。視窗位置在最小化前保存,再開啟時回到原位。
- **原生最小化(Show Desktop、Win+D、工作列右鍵)也一併收進系統匣**：面板是無邊框視窗,但這些系統層級的操作仍能觸發原生最小化。若只改按鈕,同一個動作會因為觸發方式不同而有兩種結果。
- 從系統匣重新開啟改用 `show()` 而非 `restore()`——`restore()` 對已隱藏的視窗不會有反應,會讓系統匣圖示看起來像壞掉。

## [0.35.0] - 2026-08-02

### 新增
- **Windows 面板補上視窗與產品入口**：所有面板新增原生最小化按鈕；HTML 功能表與系統匣選單新增「關於」，顯示目前程式版本與官方 GitHub 網址。

### 變更
- **面板入口名稱與動作更明確**：「更換面板」改名為「功能表」，並把 AI 圓桌討論加入該功能表；原本容易和程式更新混淆的「立即更新」統一改為「更新用量」。
- **路線圖改用 Phase A–D 表示未來工作順序**：不再把尚未完成的里程碑綁定已被實際發版使用的 v0.32–v0.35 版號，避免把規劃誤讀成 release 內容。

### 修正
- **最小化後可由系統匣正常還原**：面板現在會追蹤最小化狀態；再次點擊系統匣圖示時會還原視窗，而不是因仍被視為可見而把它隱藏。

## [0.34.0] - 2026-07-31

### 新增
- **面板與 `--doctor` 現在共用同一套健康判定**：新增 `provider_probe`，是唯一把檔案變成事實的地方，兩個介面都呼叫它。先前兩邊用各自的程式碼讀同樣的檔案，這正是它們對同一個情況給出不同說法的原因——而共用模型本來就是為了解決這件事。面板 payload 每個 provider 都帶 `state`／`reason`／`nextStep`／`updatedAt`，文字由同一組 i18n key 解析。健康狀態取得失敗時面板照常渲染：**診斷不該成為畫面空白的原因**。

### 測試
- **符號連結分支在無權限的機器上也覆蓋得到（P4）**：`Path.symlink_to()` 需要 `SeCreateSymbolicLinkPrivilege`，實查確認該權限**根本不在 token 裡**（不是「有但停用」），所以只剩開啟開發人員模式或提升權限兩條路——都是系統設定，由維護者決定。但被測分支的契約是「`lstat().st_mode` 不是一般檔案就跳過」，所以新增一條測試讓 `lstat` 對一個真實、過期、名稱吻合的檔案回報 `S_IFLNK`，走完同一條分支，並配一個控制組證明同一檔案沒偽裝就會被刪。本機現在覆蓋得到目錄、junction、符號連結三種輸入。

## [0.33.0] - 2026-07-31

### 新增
- **人才市場支援 Cursor**：`~/.cursor/agents/<id>.md`。Cursor 官方文件載明與 Claude Code 同為 markdown + YAML frontmatter，所以共用同一個 renderer——**若照 Codex 的 TOML 產生會得到 Cursor 讀不懂的檔案**。偵測依據同樣是 `~/.cursor/` 存不存在。

### 變更
- **根目錄的 19 個模組依職責歸進套件**：`providers/`（10 個資料來源與快取）、`council/`（6 個 AI 圓桌）、`state/`（3 個純狀態投影）。根目錄從 56 個 `.py` 降到 37 個。**檔名一律不改**，import 寫成 `from providers import codex_loader`，所以模組名仍然可 grep。**五個 hook 腳本刻意留在根目錄**——它們會被複製到 `~/.claude/` 由使用者自己的 `python3` 執行，變成套件成員會讓所有已安裝的 hook 壞掉，而測試抓不到。
- **README 的「文件」章節補上遺漏**：Codex 的覆核、AGENTS.md、NOTICE.md、實機證據目錄。

## [0.32.0] - 2026-07-31

### 新增
- **人才市場改為安裝進每一個實際存在的 AI 工具**：先前只寫進 `~/.claude/agents/`，所以 Codex 使用者裝了角色卻叫不出來。現在會偵測這台機器上實際有哪些工具並各自安裝——Claude Code 用 `~/.claude/agents/<id>.md`（YAML frontmatter），Codex 用 `~/.codex/agents/<id>.toml`（`developer_instructions` 區塊）。**兩種格式不能互相複製**，所以分別產生；沒安裝的工具完全不碰。偵測依據是該工具自己的設定目錄存不存在。
- **產品路線圖**：新增中英文 `ROADMAP.md`／`ROADMAP.en.md`，以 v0.31.2 為基準，定義 v0.31.x 至 v1.0 的產品優先序、里程碑、完成條件、衡量方式與明確不做的範圍；D-13 記錄「先建立信任合約，再擴張 provider 與功能」的取捨，雙語 parity gate 也開始檢查這組文件。
- **新增 4 組人才市場、共 12 個角色**：文字工作台（技術文件、無情編輯、在地化）、產品決策組（範圍削減、使用者訪談、定位批評）、資料分析組（SQL 審查、指標定義、圖表批評）、維運與安全（事故處理、威脅建模、相依稽核）。連同既有的工程小隊共 5 組 15 個角色，全部雙語。
- **面板顯示角色裝到了哪些工具**：安裝成功時刻意不彈對話框，所以改由面板狀態列出工具名稱——否則使用者無從得知 Codex 到底有沒有拿到副本。
- **檔案大小閘門**（移植自上游 `8d26748`）：`wintray.py` 設 1900 行上限。上游把同類巨石拆過兩次都長回去，因為「保持精簡」只寫在文件裡、沒有東西在擋。**降低上限是對的，調高上限是政策死掉的方式。**
- **README 新增「專案架構」章節**：根目錄 56 個 `.py` 分組說明，並標出五個**不能移動**的 hook 腳本。

### 變更
- **擁有權與飄移偵測改為逐工具記錄**：某個工具出現同名但非本程式寫入的檔案時，安裝先備份再覆寫並回報是哪個工具；移除時只要**任何一個**工具的副本不是我們的就整個拒絕——只刪我們擁有的、留下其他的，使用者會拿到半殘的角色而無從解釋。舊版狀態檔仍可讀。
- **上游追蹤的分流判準更正**：先前把「所有檔案在本 fork 都不存在」當成可自動略過，那會連 macOS 專屬修正背後**可移植的概念**一起丟掉——而移植概念正是這個 fork 的目的。現在只有純資料同步才自動略過；只動到本 fork 沒有的程式碼者改列「需要判斷是否值得移植」，附路徑、要人看。

### 修正
- **文件現況漂移**：移除已發布至 v0.31.2、卻仍重複留在 `Unreleased` 的舊內容；README 比較表也改為如實標示本 fork 已提供 AI 人才市場。
- **測試會寫進使用者真實的 `~/.codex/agents/`**：多工具安裝上線後，測試 fixture 只 patch 了 Claude 的路徑。
- **`persona_store` 的目標清單在 import 時就凍住路徑**，使得測試 patch 不到、會寫進真實家目錄。改為呼叫時才建構。
### 變更
- **上游追蹤改為每日執行，並自動分流不相關的 commit**：上游幾乎每天 commit，多數是 `chore: sync AI updates`（只動本 fork 已移除的 `ai_updates.json`）或 macOS 專屬修正（只動 `menubar.py` 之類本 fork 沒有的檔案）。檢查器現在會逐筆查該 commit 動到哪些檔案，只有「每個檔案在本 fork 都不存在、且沒有任何新增」才歸為不影響——**新增一律要人看**，那正是上游長出新功能的樣子。只有需要人工審視的那一組非空時才開 issue，所以排程從每週改為每日只換來更短的延遲、不製造雜訊。規則見 `docs/UPSTREAM.md`。
- **CHANGELOG 改為繁體中文預設**：`CHANGELOG.md` 是繁中，英文移至 `CHANGELOG.en.md`，與 README、ROADMAP、CONTRIBUTING、SECURITY 一致。系統匣的「變更紀錄」選單依介面語言開對應版本。`docs/DEVELOPMENT` 維持英文預設——它寫給貢獻者，不是使用者。

### 移除
- **移除「AI 更新日報」，選單改為「變更紀錄」**：該頁面的四分之三是上游在一個**非公開 repo** 裡編寫的第三方工具更新（Claude Code、Codex、Antigravity、GitHub CLI）——我們既寫不出來、壞了也修不了，而這個 fork 的立場是獨立維護。剩下的四分之一則是本專案的 CHANGELOG 再渲染一次。系統匣選單現在直接開啟本專案的變更紀錄，並依介面語言選擇中英文版。一併移除 `ai_updates.json`、`scripts/build_ai_updates.py`、`scripts/sync_ai_updates.py`、`docs/ai-updates/`、排程 workflow，以及本機與 CI 的 ai-updates 閘門（五道閘門）。順帶清掉早已無程式引用的報告區塊樣式與 4 個孤兒 i18n key。

### 新增
- **`ProviderHealth` 共用狀態模型**：Claude、Codex 與 Antigravity 改用同一套語彙描述「資料還能不能用」——`ready` / `stale` / `missing` / `misconfigured` / `unavailable` / `error`，每個結果都帶原因與下一步。先前三者各自判斷且互不一致（Codex 15 分鐘算舊、Antigravity 20 分鐘算舊；健康時一個回 `None`、一個回 dict），`--doctor` 又印第三套措辭。`--doctor` 是第一個消費者；面板接線見 ROADMAP v0.32.0。設計理由見 `docs/DECISIONS.md` D-11。
- **`tools/verify_discussion_layout.py`**：在真實 WebView2 開窗並量測 DOM 幾何，把「下拉選單被切掉」變成可比對的像素數，取代肉眼看截圖。
- **`scripts/package_windows.ps1`**：本機與 release workflow 共用同一支打包腳本。先前 CI 壓縮目錄、本機壓縮內容，同一個檔名下發出兩種不同結構。

- **`pyinstaller` 納入 `uv.lock`**：先前它在 lock 之外用 `uv pip install` 另裝，導致每次 `uv sync` 都把它與六個相依當成多餘套件刪掉再重裝。建置工具版本現在也被釘住，CI 與本機一致。理由見 `docs/DECISIONS.md` D-12。
- **開發文件補上 OneDrive 內 checkout 的處理方式**：用 `UV_PROJECT_ENVIRONMENT` 把虛擬環境移出雲端佔位目錄樹；`tools/dev_check.ps1` 已改為尊重該變數。
### 修正
- **發版版號防護（P6）**：`build_windows.ps1` 建置前清除殘留的 `*.egg-info`，建置後以 `agentdeck.exe --doctor` 比對 `pyproject.toml`，不符就讓建置失敗；release workflow 另外比對 tag。舊 egg-info 會讓 `importlib.metadata` 先命中並蓋掉 pyproject fallback，曾實際建出標著 `0.31.1` 的 `0.31.2` 產物。CI 全新 checkout 沒有 egg-info，所以這個缺陷只在發版的那台機器上出現。
- **AI 圓桌參與者卡垂直裁切（P5）**：換列讓卡片變兩列高之後，`.controls-scroll` 仍是 `min-height: 0`，900×640 下模型與 persona 下拉選單被容器切掉 24px。已改為保留區段標題加一張完整卡片的高度，並放寬 `.setup` 的 `max-height`。以 3 種 DPI × 2 種尺寸的實機矩陣驗證，證據見 `docs/release-evidence/2026-07-31-discussion-layout.md`。

## [0.31.2] - 2026-07-31

### 修正
- **更新檢查查的是本 fork 的版本**：`update_checker.py` 原本查詢上游 `aqua5230/usage` 的最新 release，等於會通知使用者去更新到別的專案的版本；User-Agent 也改為 `agentdeck/<version>`。單元測試同時鎖住 URL 與 header。
- **移除會下載上游程式碼的安裝腳本**：`scripts/install-hook.sh` 會從上游的 raw URL 抓 `usage_statusline.py` 裝進使用者的 `~/.claude/`。它是給 macOS `.app` 使用者的 bash 腳本，在這個 Windows 專用 fork 既跑不到、又會把上游程式碼裝到使用者機器上。
- **AI 圓桌參與者卡在預設視窗寬度下裁切**：`participant-head` 原本把 badge、名稱、主持按鈕與兩個固定 128px 控制項塞進單列，900×640 下模型名稱被擠掉。設定欄較窄時改為換列。**實機重驗結果為部分修正**——名稱可讀、水平捲軸消失，但卡片變兩列高後下拉選單改被垂直切掉，詳見 `REVIEW_Claude.md` P5。
- **測試斷言錯位**：新增參與者換列測試時，`test_drain_limit_and_shared_serializer` 的 `EVENT_DRAIN_LIMIT` 斷言被併進了新的 CSS 測試尾端。兩者都仍會通過，所以閘門抓不到；已歸位。

### 變更
- **CI 與本機閘門一致化**：`check.yml` 補上雙語文件對稱性與 AI 更新頁兩道檢查（先前只在本機 `dev_check.ps1` 跑），CI 與 release 都加上 `uv lock --check`。本機閘門由四道變六道。
- **改為 uv virtual root、不再宣告 wheel 建置**：移除過時的 `[build-system]` 與 `[tool.setuptools]` py-modules 清單（其中仍列著已更名的模組），改為 `package = false`。正式產物一律由 PyInstaller 建置。版號改由 `pyproject.toml` 讀取的既有 fallback 路徑供應，已實測。
- **`REPO_REVIEW.md` 改名為 `REVIEW_Claude.md`**：Claude 與 Codex 的覆核各自維護一份（`REVIEW_Codex.md`），對彼此改動的意見寫在自己那份裡。

## [0.31.1] - 2026-07-30

### 修正
- **介紹頁與 README 的平台與名稱敘述**：標題、標語、導覽列品牌、安裝卡與功能卡仍寫著「usage」與「macOS menu bar」，其中「5 語言介面」那張卡在本 fork 已縮成兩語，屬於不實描述。全部改為 Windows 系統匣與雙語，兩份語言表各 73 個 key、實際渲染後零殘留。
- **下載指示的檔名**：README 仍寫 `usage-windows.zip` 與 `usage.exe`，但建置腳本早已產出 `agentdeck-windows.zip` 與 `agentdeck.exe`——照著做會找不到檔案。
- **頁尾失效連結**：OpenSSF Best Practices 與 Buy me a coffee 兩個連結指向上游、且已無 href，直接移除；Releases 補上本 repo 的連結。

### 變更
- **美術資產去除上游品牌**：`docs/hero.png` 移除原作者的應用程式圖示，字標與副標改為 agentdeck／Windows Tray App（背景以調和修補重建，無補丁接縫）。`docs/readme-logo.png` 換成本專案原創標記（一疊卡片＋終端提示符，由 `tools/make_logo.py` 產生），favicon 指向它；og:image／twitter:image 改指 hero。上游的管家貓場景插畫依 AGPL-3.0 保留使用，來源已記於 `NOTICE.md`。
- **移除 `docs/showcase.{en,zh-TW}.png`**：macOS 實機照，README 改用 hero 橫幅後已無引用。

### 測試
- **`test_keeps_matching_directory_and_symlink` 拆成三條**：原本一條測試同時涵蓋目錄與符號連結，沒有符號連結權限的機器會整條失去覆蓋。新增的 junction 案例是一般 Windows 使用者就能建立的 reparse point（實測免權限、`lstat` 報 `S_ISDIR`），走同一條「非一般檔案不刪」分支，因此本機仍覆蓋得到該行為，只有符號連結變體會被 `tools/dev_check.ps1` 排除。
- **AI 圓桌視窗首次實機開窗驗證**：`REPO_REVIEW.md` 原本聲稱已實機驗證，但測試套件不會啟動 GUI loop。實際開窗確認視窗建立、四個區塊完整渲染、關閉乾淨；同時發現參與者列在 900×640 下被裁切，已記為 P5。

## [0.31.0] - 2026-07-30

### 變更
- **改名為 agentdeck**：`usage` 只描述了額度監看，但這個程式還有多模型圓桌討論、角色安裝、報告分析、省 token 模式——名字說不出一半。使用者碰得到的東西全部改名：執行檔、statusLine hook 與狀態檔、settings key、`~/.agentdeck/`、`~/.agentdeck-reports/`、`AGENTDECK_*` 環境變數。內部模組檔名刻意維持 `usage_*`，改它要動到每一個 import 卻沒有使用者價值。**沒有相容層**，既有安裝必須先用舊版的 `--unsetup` 移除，再安裝新版。
- **面板首次開啟的角落跟著工作列走**：原本寫死在右下角，那只有工作列在底部時才靠近通知區。拖曳與記住位置的行為不變。
- **開發文件合併**：上游那兩份 macOS 導向的 `DEVELOPMENT` 還在講 menu bar、`.app` 打包與 LaunchAgent，已由準確的 Windows 版取代，644 行縮到 156 行。

### 新增
- **AI 人才市場改為自製開源版**：上游的角色內容來自一顆閉源二進位，其原始碼與發佈 repo 對外都是 404、且只有 macOS 版——任何人 clone 公開 repo 在兩個平台上都用不到這個功能。改由 `persona_store` 提供：角色定義放在 repo 的 `personas/*.json`，安裝後成為一般的 Claude Code subagent（寫入 `~/.claude/agents/`），手動改過會標示為 drift 並提供還原。**若你原本已有同名 agent，安裝會先備份再覆寫，且解除安裝絕不刪除不是我們寫的檔案。**
- **每週上游審視**：上游仍活躍，因此新增排程 workflow，回報比 `docs/UPSTREAM.md` 的 `last_reviewed` 更新的 commit，並開一張追蹤 issue。採用就推進兩個標記；不採用只推進 `last_reviewed`，但必須在 Skipped 表補一列理由——只推進標記卻不記理由，等於把「當初為什麼跳過」丟掉。

### 變更
- AI 圓桌討論的平台中立部分移到 `discussion_assets`，`discussion_window_win` 專責 pywebview 外殼。macOS host 已移除。

### 新增
- **動作失敗會說出來，不再靜默**：安裝 statusLine hook、切換 hook、切換 session resume 或省 token 模式、產生報告，這五件事失敗時原本完全沒有回饋。其中最糟的是 hook 安裝失敗——面板會永遠顯示 `--`，而那跟「還沒有資料」長得一模一樣，使用者無從分辨。現在每一項都會回報結果，有錯誤訊息就一併附上。
- **更新提示可以跳過版本了**：Windows 原本只有兩個按鈕的對話框，「跳過這一版」無處可放。現在是三鈕對話框。按鈕文字由 Windows 決定，因此三個選項的對應寫在訊息內容裡。Escape 與關閉鈕都是「稍後」而非「跳過」——因為對話框被關掉就永久隱藏該版更新，是不可接受的。
- **自動每日更新檢查**：README 一直寫著「每天最多一次查 GitHub」，但 Windows 上只有手動選單項，這件事從未真的發生。現在每日檢查會執行，並採用自動檢查偏好、一天一次的間隔、近期「稍後」的冷卻，以及已跳過的版本。
- **功能啟用時會自我說明**：pystray 的選單項無法帶 tooltip，上游為進度管家、省 token 模式、螢幕保持喚醒提供的滑鼠提示文字因此無處安放。現在三者都在啟用時說明一次，比照螢幕保持喚醒原本的做法。

### 變更
- `update_gate` 新增 `UPDATE_DISMISS_SECONDS`、`dismissed_recently()`、`should_prompt()`、`resolve_message_box_choice()`。冷卻時間與其判斷原本住在 `menubar.py`，隨 macOS 移除而消失；改放中立模組後，閘門判斷與對話框回傳碼映射都有單元測試守著，不再只能靠開對話框手動點。
- README 兩版都改為描述 Windows 專用的程式：移除 Homebrew、`.app`、Gatekeeper 與 `launchctl` 相關排查，AI 更新日報連結改指向本 fork 自己的頁面。

### 移除
- **macOS 支援**：本 fork 專注 Windows，因此移除 PyObjC 選單列（`menubar.py`）、WKWebView 彈出面板（`panels/web_panel.py`）、LaunchAgent 開機項（`login_item.py`）、py2app 打包（`setup_app.py` 與周邊 shell 腳本）與 macOS CI job，連同 PyObjC 相依與 macOS 語系偵測。過程中**沒有任何東西需要移植**——`wintray.py`、`win_login_item.py`、`scripts/build_windows.ps1` 本來就是對應的 Windows 版本，所以這是移除冗餘而非移除能力。平台中立的模組保留原本的 `menubar_*`／`panels.*` 命名，且仍是命脈，不可依檔名誤刪。

### 新增
- **AI 圓桌討論支援 Windows**：原本僅 macOS。它的邏輯本來就是平台中立的，因此只重寫了視窗外殼——掛在系統匣既有 GUI 迴圈上的第二個 pywebview 視窗。可從系統匣選單開啟。

## [0.30.0] - 2026-07-29

### 修正
- **Windows 面板在縮放螢幕上會開在看得到的位置**：pywebview 會呼叫 `SetProcessDPIAware()`，因此 Win32 回傳的每個矩形（`SPI_GETWORKAREA`、`GetMonitorInfoW`）都是**實體**像素；但 pywebview 自己的 `move()` / `resize()` / `x` / `y` 用的是**邏輯**像素，並且會自行乘上螢幕縮放。系統匣面板把實體工作區直接餵給 `move()`，座標於是被縮放了兩次——3840×2160 螢幕在 225% 下，面板被送到邏輯 x=3408，換算成實體是 7668，遠在 3840 像素螢幕的右邊界之外。視窗其實有開，只是開在沒人看得到的地方；這也讓系統匣圖示看起來像沒反應（每次點擊其實都在切換一個看不見的視窗），並讓記憶的視窗位置還原錯誤。工作區現在會在讀取的單一位置換算成邏輯像素，依據面板即將前往的那個螢幕的有效 DPI。

### 變更
- **介面語言精簡為繁體中文與英文**：本 fork 從 `i18n.json` 以及四個各自帶了一份語言表的 stdlib-only hook 腳本中，移除簡體中文、日文、韓文三個區段。語系判定改為把**所有**中文語系（含簡體）都收斂到繁體中文，其餘一律回退英文，因此不會有任何系統落到沒有翻譯的狀態。以個人 fork 而言，五套需要手動同步的翻譯是只有成本沒有讀者；兩套維持正確，勝過五套逐漸漂移。自帶翻譯表的介紹頁（`docs/index.html`）也一併精簡。

### 修正
- **AI 圓桌討論的錯誤訊息不再被無關的環境變數打碎**：CLI 參與者失敗時，診斷文字會被掃過一遍，把「*名稱*看起來像機密」的環境變數（`TOKEN`、`KEY`、`SECRET`、`AUTH` 等）的值換成 `[REDACTED]`。掃描範圍是整個繼承下來的環境，而替換又沒有設下最短長度——於是像 Claude Code 自己注入的 `CLAUDE_CODE_SDK_HAS_HOST_AUTH_REFRESH=1` 這種只是名稱撞到的無害旗標，會把訊息裡**每一個** `1` 都換掉，`CLI exited with status 1` 變成 `CLI exited with status [REDACTED]`。現在長度不足 8 個字元的值不再塗銷，這個門檻遠低於任何真實憑證的長度，原本真正受保護的內容不會因此外露。

## [0.29.8] - 2026-07-29

### 修正
- **Windows 版面板不再每次切換造型就跳回主螢幕**：把面板拖到第二個螢幕後，只要切換面板造型（或主題），視窗就會被強制拉回主螢幕。Windows 的 `SPI_GETWORKAREA` API 固定只回傳「主螢幕」的可用範圍，不管視窗實際在哪個螢幕，每次重新定位都拿這唯一一塊範圍去夾視窗座標——所以拖到第二螢幕的視窗，下次面板重新載入時就被夾回主螢幕。現在改成用視窗目前（或上次存檔）的座標，透過 `MonitorFromPoint`/`GetMonitorInfoW` 查出它實際落在哪個螢幕，再取那個螢幕的可用範圍，拖到第二螢幕的視窗切換面板後會留在原地。順帶修掉單一螢幕上的相關問題：切換面板時原本會把記住的內容高度重設成 `None`，導致新面板真正的高度量出來之前，視窗會先被夾去符合每個面板寫死、接近全螢幕高的估計值（`PANEL_HEIGHTS`），可能把拖曳中的視窗推向螢幕頂端；現在改成保留切換前那個面板的實際量測高度當過渡期估計值。

## [0.29.7] - 2026-07-29

### 修正
- **面板底部不再留一條空白**：面板高度原本取自每個面板寫死的常數，只要實際排版比登記的數值矮，頁尾下方就會空出一塊。最常見的觸發情況是 Codex 只回報週視窗、沒有 5 小時資料，額度卡因此少掉一列。現在面板會在每次更新後量測自己的自然高度，視窗跟著調整並限制在螢幕可用範圍內；登記的常數保留為量測前的預設值，以及量測結果不可用時的後援。刻意留白讓整窗背景透出來的面板——只有世界盃的球場屬於這種——會標記該區域，量測過程放開版面高度限制時不會塌陷，維持設計高度。

## [0.29.6] - 2026-07-29

### 修正
- **Windows 版 Claude Code 面板不再永久卡在 `--`**：安裝程式原本只用 `shutil.which()` 找到 `python`/`py` 就直接採用，沒有驗證它真的能執行——導致沒裝真正 Python 的 Windows 機器上，statusLine hook 會被悄悄接到 Windows 10/11 內建、用來導去微軟商店的「App Execution Alias」空殼 `python.exe`/`python3.exe`。這個空殼每次刷新都靜默失敗，`agentdeck-status.json` 永遠不會被寫出來，面板因此永久顯示 `--`——不是「還在載入」的過渡狀態。安裝程式現在會先實際執行候選路徑的 `--version` 驗證能不能跑，跑不動就跳過換下一個。

## [0.29.5] - 2026-07-27

### 變更
- **AI 圓桌討論每輪省下更多 Claude 額度**：沒帶專案資料夾時，`claude -p` 呼叫原本完全不傳 `--tools`，導致 Claude Code 每輪都把完整內建工具集（Bash、Edit、Write 等等）的定義塞進輸入內容，即使圓桌的提示詞早就告訴參與者不要呼叫任何工具。現在沒帶資料夾時會傳 `--tools ""` 關閉工具；每次 Claude 呼叫也都加上 `--exclude-dynamic-system-prompt-sections`，讓 system prompt 前綴在各輪之間保持位元不變，提高命中 Anthropic 自動 prompt 快取的機會。Codex 與 Antigravity 參與者不受影響。

## [0.29.4] - 2026-07-26

### 新增
- **圓桌討論中途可以插話**：新增一個預設關閉的「輪次之間讓我補充」開關，開啟後每輪（第二輪起）開始前會先暫停，讓你針對剛聽到的內容補一句——例如「我們只有單機部署，不考慮叢集」——而不必眼睜睜看討論走偏，或整場停掉重跑。暫停最多等 5 分鐘，留白直接略過；補充完之後的流程跟原本完全一樣。
- **看得出誰不同意，不只是幾票**：主持人總結下方的共識計票，現在會列出每位參與者的真實名字對應各自的立場，反對與替代方案的意見還會用顏色標出來——不再只是一句「2 位同意、1 位提出替代方案」，逼你回頭翻逐字稿才知道是誰。
- **五種討論基調自己會解釋自己**：基調選單下方多了一行白話說明，例如選到「魔鬼代言人」會顯示「AI 會刻意站到相反立場，測試看似合理的結論能否經得起反駁」，第一次用的人不用再自己猜「對立挑錯」跟「魔鬼代言人」差在哪。

## [0.29.3] - 2026-07-25

### 修正
- **選單列神獸不再吃掉三分之一顆 CPU**：鳳凰、肥龍、獅子原本各自跑一個計時器，而且每換一格圖都會把整條選單列標題重送給系統重畫——系統收到就會把整串文字重新排版、重新量寬度，過程中還去問一次目前偏好哪國語言。三隻同時全速動的時候，等於每秒重排 60 次，實測在面板關著的狀態下就吃掉 30～33% 的一顆核心；更麻煩的是這筆開銷正好在你最忙的時候出現，因為神獸只有在你正在消耗額度時才會動。現在三隻共用一個計時器，最快的換格間隔從 0.05 秒放寬到 0.10 秒（18 像素的小圖上肉眼分辨不出差別），而且沒有任何一隻該換格的那一輪會直接跳過重畫。原本掛在動畫路徑上的用量速率查詢——每次 30 秒快取過期就在主執行緒上檢查 2,858 個歷史檔案——移到背景更新，選單列的文字與圖示片段也改成快取重用，不再每格重建。動畫效果不變，實測 4.2～5.9%。

### 變更
- **供應商忘記清掉的服務警示不再一直掛著**：狀態頁可能在事故結束後很久，仍把某個元件標記成效能降級，而面板無從分辨這跟真正出問題有什麼不同。現在有兩條規則讓這種警示自動退場，而且都只對最輕微的「效能降級」生效，部分中斷與大規模中斷永遠不會被藏起來。第一條：頁面上所有未解決的事故都停在「監控中」——這是供應商自己用來表示「修復已經上線，正在觀察」的說法——且超過四小時沒有動靜，就先不顯示，直到狀況有變。第二條：同一個異常狀態連續觀察超過 24 小時都沒變，視為殘留。第二條規則計時的是 usage 自己看到的時間，而不是相信對方頁面上的時間戳：OpenAI 那頁全部 25 個元件（連正常的都算在內）共用同一個兩週前的時間戳，可見那個欄位記錄的是元件何時被建立，不是狀態何時變動過。

## [0.29.2] - 2026-07-25

### 修正
- **圓桌共識計票不再漏算意見**：表態標籤原本只比對發言第一行的最開頭，所以標籤出現在幾個字之後、或落在第一行結尾的互評，會被當成沒表態、整票從計數裡消失。現在改為掃過整個第一行，而且必須恰好出現一種標籤才計入；一則同時引用好幾種標籤的發言維持「未表態」，不會被替它猜一個。
- **每位被選中的參與者都會顯示打勾**：標示「這位已加入討論」的打勾是用 CSS `::after` 疊在頭像上，而這種疊加在替換元素（`<img>`）上不會被畫出來。結果只有頭像走內嵌 SVG 後援的那位（Antigravity）看得到勾，用圖片圖示的兩位（Claude、Codex）看不到，明明全選卻像只選了一個。現在三位都改用容器元素承載這個疊加。

### 變更
- **「開始討論」按鈕變灰時會說明原因**：按鈕下方會直接寫出缺什麼——還沒輸入討論問題、還沒選參與者，或討論正在進行中——不再只留一顆灰按鈕讓人猜。這行說明用 `aria-describedby` 綁在按鈕上，並放在狀態區塊裡，所以鍵盤與螢幕閱讀器使用者也拿得到，不只有滑鼠停留的人看得到。
- **主持人星號分得出誰是現任**：三顆星原本的無障礙名稱一模一樣，螢幕閱讀器說不出哪個位子在主持。現在每顆星會表達自己的按下狀態，提示文字也跟著顯示「目前主持人」或「設為主持人」。
- **圓桌互評表示同意時必須給理由**：以同意立場開頭的參與者，必須說明自己檢視了什麼、為何同意、還有哪些顧慮，避免用蓋橡皮章的方式達成共識。
- `setuptools` 升到 83.0.0。

## [0.29.1] - 2026-07-25

### 新增
- **圓桌參與者可以戴上 AI 人才市場的角色**：每個位子的模型選單旁多了角色選單，列出你人才市場裡的專家（合約審閱、前端、資安稽核等等）。角色的專業會以提示詞前綴注入，所以同一個 CLI 可以坐兩個位子、戴兩張不同的面具。角色依團隊包分組，收合起來只看得到團隊包名稱，五十幾個角色不再拉成一長條。角色內容是執行時向人才市場的 CLI 取得，不會打包進 usage。
- **圓桌新增五種辯論風格**：決定第二輪起所有參與者的討論基調——建設性找共識、對立挑錯、協作補充、蘇格拉底式追問底層假設，或魔鬼代言人。不論選哪種風格，參與者開頭必須表態的規則都保留。
- **圓桌會統計共識，也可以提早結束**：參與者互評時開頭的表態標籤現在會計票，顯示在總結上方。打開「達成共識就提早結束」，只要某一輪全體同意就直接收尾，不必把預設的輪數燒完。該輪若有人沒能完成發言，就不算達成共識。

### 變更
- **主持人看不到誰說了哪句話**：交給主持人的逐字稿改為匿名，它無法偏袒自己那個 CLI 寫的答案。總結送到你眼前和匯出的 Markdown 之前會還原真名，所以你讀到的仍然是「Claude 主張……」而不是「參與者 A 主張……」。參與者自己的發言則原封不動送出——討論主題本身就是 Claude 或 Codex 時，內容不會被改壞。

## [0.29.0] - 2026-07-25

### 新增
- **AI 圓桌討論**：新增選單列視窗，讓 Claude Code、Codex、Antigravity（agy）針對你給的題目進行多輪討論。可選擇哪些 CLI 加入、各自用哪個模型（Claude 選 Opus／Sonnet／Haiku，Codex 選 Terra／Luna／Sol，Antigravity 可選多款 Gemini 模型），設定 1～5 輪，也可以指定其中一位參與者在結尾寫總結當主持人。討論一開始，設定面板會收合成一條狀態列，把整個視窗高度讓給討論歷程與總結。
- **開始前就看得到圓桌的花費**：開始前的預估區現在會顯示大約會花多少 token，不只是 CLI 呼叫次數；選到 3 輪以上時會變成琥珀色，並用「約 2 輪的幾倍」直接比給你看——每多一輪都比上一輪貴，因為每位參與者每輪都要重讀前面所有發言。
- **圓桌支援圖片附件與唯讀的專案資料夾**：可直接拖曳或貼上（Cmd+V）圖片到題目欄，每位參與的 CLI 都會拿到讀取權限；也可以附上一個工作資料夾，讓參與者能參考真實的專案檔案，但不能寫入。

## [0.28.21] - 2026-07-24

### 新增
- **新增 Claude Code、Claude API 與 Codex API 異常的服務狀態橫幅。** `usage` 讀取 Claude 與 Codex 官方公開的 Statuspage.io 服務狀態頁；只有受影響服務發生故障或效能降級時，才會在面板底部顯示橘紅警示橫幅。絕不呼叫 LLM 用量 API。
- **所有有底部欄的面板都支援服務狀態橫幅。** 各面板的警示色會配合自身主題；使用者隱藏某個工具卡時，也不會顯示該工具的橫幅。
- **服務狀態橫幅文字已涵蓋全部五種介面語言。** Antigravity 因沒有可用的公開狀態頁，暫不支援。

### 變更
- **八個主題面板底部的速率與狀態資訊改為左右並排。** 現在與預設面板一致，不再上下堆疊。

### 修正
- **即時用量速率分類重新能分辨重度使用。** 過去重度使用者會永遠停在 Heavy，因為 burn rate 把 `cache_read` 也算進分子；這是計價近乎免費、代表對話長度而非用量強度的提示快取重讀。現在排除 `cache_read`，Idle / Normal / Active / Heavy 的門檻也從每分鐘 50 / 250 / 1000 重新校準為 500 / 2500 / 6000 tokens。
- **popover 面板高度現在會算入服務狀態橫幅。** 橫幅出現時，面板會正確長高容納它，不再擠壓內容。

## [0.28.20] - 2026-07-24

### 修正
- **「5 小時自動連線」在第一次 ping 之後就完全不再啟動。** 0.28.17 把原本的「距離上次 ping 滿 5 小時」節流改成「認 reset 邊界去重」，但這個做法只有在邊界會持續更新時才成立——而它不會：自動 ping 打的是 headless 的 `claude -p`，不會觸發 Claude Code 的狀態列 hook，`agentdeck-status.json` 因此一直回報那個已經處理過的邊界，keeper 就此永久卡死。實測有機器連續 23 小時沒有自動開過視窗，同一個開關下走冷卻時間的 Antigravity keeper 卻一切正常。邊界判斷保留（真正換窗時它能立刻反應），另外並行加上 5 小時 5 分的冷卻，作為資料失去更新時的第二條獨立恢復路徑。既有的安全條件一個都沒動，視窗還活著時依然不會誤 ping。
- **`~/.agentdeck/` 會累積孤兒暫存檔。** 所有原子寫檔都在 `finally` 區塊裡刪掉自己的 `mkstemp` 暫存檔，但 app 被強制結束或寫到一半當掉時，那段根本不會執行。實測有安裝在十二天內累積了 40 MB，主要來自寫入最慢、最容易被中斷的大型 JSONL 快取。現在啟動時會掃過 `~/.usage` 與其下一層 `*.d` 目錄，只刪掉「檔名符合 `mkstemp` 形態」且「24 小時沒有被動過」的普通檔案——這個門檻遠長於任何一次寫入，因此不會刪到另一個 usage 行程正在寫的暫存檔。符號連結與目錄無論檔名多像都不會被碰。

## [0.28.19] - 2026-07-23

### 新增
- **Windows tray 現在也有跟 macOS 一樣的「5 小時自動連線」開關。** 把既有的 `window_keeper` 自動 ping 邏輯接進 `wintray.py`，每次刷新後觸發；開關同時出現在 tray 選單和 HTML 面板選單，並補上 Windows 版的開啟說明文字（設定 → 電源與電池），五種語言都有。另外也補上 `claude`/`agy` 執行檔在 Windows 上實際安裝路徑的備援位置。

## [0.28.18] - 2026-07-22

### 修正
- **自 Antigravity CLI 1.1.5 版更新後，額度卡卡在錯誤的數字不會動。** Antigravity CLI 把 OAuth 憑證從本機的一份純文字檔搬進了 macOS 鑰匙圈（`security` 服務名 `gemini`、帳號 `antigravity`，內容是 `go-keyring-base64:` 包一層的 JSON），配額查詢的後端網域也從 `cloudcode-pa.googleapis.com` 換成 `daily-cloudcode-pa.googleapis.com`。額度卡當時繼續讀那份已被棄用的舊 token 檔，靜默地拿一個過期授權去刷新，回傳的數字因此跟 CLI 自己 `/quota` 顯示的對不上。現在改成優先讀鑰匙圈裡的憑證（讀不到才退回舊檔案），並打新的後端網域。

## [0.28.17] - 2026-07-21

### 修正
- **經典彈出視窗footer狀態換到第二行時，不再擠壓 Claude 卡片。** 較長的狀態警告（例如 hook 損壞/需重啟）會把底部狀態小標籤擠到第二行，多出約 30px 的高度，原本固定的彈出視窗高度沒算進去；flex 排版因此擠壓了設為隱藏溢出的 Claude 卡片，切掉了它的每週重置那一行。
- **自動啟動 5 小時計時可能悄悄漏掉某次重置邊界。** keeper 原本的 5 小時自我節流是從「上次 ping 的時間點」起算，可能跟真實的額度重置邊界對不準時間、導致某次 ping 被整個跳過——變成要等你自己跟 Claude 講話，下一輪 5 小時才會開始算。現在改成用實際重置邊界去重，不再單純比時間，時間對不準也不會再漏掉。

## [0.28.16] - 2026-07-21

### 改善
- **大幅降低閒置時的 CPU 與磁碟讀寫。** 歷史紀錄掃描現在改用 FSEvents（macOS 檔案變更通知）回報的路徑，只檢查有變更的檔案，不再每次刷新都把 Claude/Codex 上千個 session 記錄檔全部重新列舉並讀取檔案資訊；仍會定期做一次完整掃描當保險。開機不再無條件重新下載價格表或檢查更新——兩者現在都會先看快取夠不夠新鮮才決定要不要連網。Codex 額度讀取改為共用同一份檔案索引，不再重新掃描 session 目錄；SQLite（資料庫）讀取（對話串資訊、額度紀錄）在資料庫檔案沒變時會直接略過、不重新開啟連線。磁碟上的解析快取改成 32 個分桶儲存，單一活躍 session 只會重寫自己那一桶，不是整個數十 MB 的快取檔案。

## [0.28.15] - 2026-07-19

### 變更
- **自動啟動現在合併為 Claude 與 Antigravity 共用的一個開關。** 開啟後會同時啟動兩個 keeper；先前只開過任一個舊開關的使用者，會自動視為已開啟兩者。

### 修正
- **Antigravity 自動啟動從未觸發，卡片還顯示幽靈倒數。** Antigravity 額度 API 在 5 小時視窗完全未使用（剩餘 100%）時，回報的重置時間是會滑動的佔位值（永遠「約 5 小時後」）。0.28.14 的觸發條件把任何倒數都當成「視窗已在跑」，因此從未送出啟動請求；現在改為剩餘 100% 本身即代表「沒有進行中的視窗」（每五小時最多一次的節流不變）。卡片也不再把佔位值畫成即時倒數——剩餘 100% 時改顯示「額度全滿」，直到真正的視窗開始。

## [0.28.14] - 2026-07-19

### 新增
- **Antigravity 現在也能自動啟動下一輪 5 小時計時。** 新增預設關閉的選單開關；usage 只在 agy 額度資料新鮮、不是 mock，且選中模型群組的 Session 已回滿又沒有重置倒數時，才於背景送出一次 `agy -p ok --model 'Gemini 3.5 Flash (Low)'`。功能每五小時最多觸發一次、只呼叫本機 agy CLI，開啟時也會顯示與 Claude 版相同的 Mac 睡眠提醒。

## [0.28.13] - 2026-07-18

### 修正
- **「自動啟動 5 小時計時」現在真的會送出訊息了**：`claude` 指令的解析清單漏掉了 `~/.local/bin/claude`（原生安裝器的預設路徑），導致在 `.app` 打包後 PATH 很窄的環境下找不到執行檔、靜默放棄。同時加強誤判防護：現在只信任狀態列 hook 的即時資料來源（備援資料源有時會把缺失的到期時間預設成讀取當下，下一輪刷新就會被誤讀成已過期），且到期要超過 2 分鐘的緩衝才觸發，過濾掉這種假陽性，也不會明顯拖延真正離開時的觸發時機。0.28.12 的提醒視窗文案同步簡化——開頭先講「睡著會暫停、醒來自動繼續，平常不用管」，睡眠設定的指引改走系統設定搜尋（實際位置與用詞因機型與 macOS 版本而異），並補一句找不到就請 Claude Code 帶你設。

## [0.28.12] - 2026-07-18

### 新增
- **新增選單開關：自動啟動 5 小時計時。** 開啟後，usage 偵測到 Claude 5 小時額度窗剛重置、且目前沒有計時在跑時，會在背景自動執行一次 `claude -p ok --model haiku`，立刻開啟下一輪 5 小時計時——適合離開電腦前先開好，回來時計時已經跑一段。預設關閉；每 5 小時最多只送一次（自我節流），不會打 Anthropic 的額度 API，找不到 `claude` 指令也只會靜默略過不影響 app。開啟當下會跳一次性提醒視窗，說明這需要 usage（連帶 Mac）保持醒著才會觸發——闔上螢幕無論如何都會讓 Mac 睡著，不受此設定影響。

## [0.28.11] - 2026-07-18

### 變更
- **HTML 用量報告不再一片黃、質感更乾淨**：金色不再是通用強調色，現在只保留給四個焦點（標題尾端、KPI 主數字、Wrapped 徽章、終端機游標），貢獻熱力圖和圓餅圖改用一致的青綠／灰紫色系。修掉三個對齊問題：KPI 六張卡片的節奏現在一致、Wrapped 區塊的總 token 數字位數多時不再和鳳凰插畫重疊、該區塊最後一張卡片不再落單獨占一行。另外清掉幾個「一看就是 AI 產生」的小毛病：`transition: all` 改成只列會動畫的屬性、卡片與區塊邊框在深色淺色模式下對比都更清楚、按鈕的按下與停用狀態有了樣式而不是套用預設外觀、動畫會尊重「減少動態效果」系統設定，分享對話框的三個表情符號圖示也換成筆觸一致的 SVG。

## [0.28.10] - 2026-07-18

### 修正
- **切換面板不再讓畫面卡出彩虹圈**：面板視圖被小容量 LRU 快取淘汰後需要冷重建時，過去每次都會重新讀檔並在主執行緒組裝 HTML；現在組裝好的內容會依面板快取，只組一次。選面板時不再於主執行緒強制呼叫 `NSUserDefaults.synchronize()`。切換面板若前後觸發兩次刷新，內容沒變時不再重複序列化與注入。從 LRU 快取淘汰舊面板視圖的動作，現在會延到點擊事件結束後才執行，不再跟新面板的建立擠在同一輪。

## [0.28.9] - 2026-07-17

### 修正
- **Claude Code 的狀態列 hook 在 Windows 上終於整套打通**：一次合併四個修正。`setup_hook` 現在優先採用全 ASCII 的 `python.exe` 路徑（若虛擬環境路徑非 ASCII 則退回系統 PATH），因為 Claude Code 在 Windows 上無法啟動路徑含非 ASCII 字元的狀態列指令；`--setup` 會遷移既有的非 ASCII 指令。五個 hook 腳本現在都改用 `sys.stdin.buffer` 讀取標準輸入並明確以 UTF-8 解碼（轉發器的子行程也固定 `encoding=utf-8`），因為 Windows 原本會用系統語言的編碼頁解碼管線傳入的工作階段 JSON，導致像 `GitHub專案` 這種路徑變成亂碼，讓 JSON 解析失敗、`agentdeck-status.json` 悄悄寫不出來。沒有設定 `LANG` 類環境變數時（Windows 常態），hook 現在會改用 `GetUserDefaultUILanguage` 判斷語言，跟系統匣既有的語言偵測邏輯一致。`get_width()` 現在會透過 `CONOUT$` + `GetConsoleScreenBufferInfo` 探測真實主控台寬度，不再固定退回 116 欄，讓寬螢幕終端機恢復顯示重置時間的「(left)」後綴。非 Windows 行為不變。

## [0.28.8] - 2026-07-17

### 修正
- **Windows 系統匣不再在 hook 已有即時資料時退回舊的配額快取**：即使 hook 已提供完整的即時 statusLine 資料，只要 `.claude.json` 備援快取的時間戳看起來較新，系統匣仍可能被它覆蓋——即使該快取描述的是另一個或已過期的工作階段。現在系統匣一律優先採用完整的 hook 資料；「完整」的判定本身也更嚴謹了——hook payload 裡若混入非數字的損毀百分比，不再被視為完整，避免損毀資料悄悄跳過快取、讓配額顯示空白。
- **Windows 系統匣的歷史掃描不再每次刷新都重新掃描所有 Codex/Claude 工作階段紀錄**：`history_source_scan()` 的結果現在會快取 30 秒，消除系統匣 UI 卡頓的主要成因。

## [0.28.7] - 2026-07-17

### 修正
- **即使 statusLine hook 沒觸發，Windows 上也能顯示 Claude 額度**：某些 Windows 環境因 Claude Code 的官方 regression 導致 hook 完全不會被呼叫，Claude 額度卡片因此永遠空白。`usage_client.py` 現在會在找不到 `agentdeck-status.json` 時，改讀 Claude Code 自己寫的 `~/.claude.json` 裡的 `cachedUsageUtilization` 當備援資料源，卡片仍能正常顯示數字。
- **Windows 上含中日韓字元的專案路徑不再讓 session hook 失效**：接續上次進度、省 token 模式與其提醒這幾個 hook 指令過去可能指向專案或 app bundle 的來源路徑，若該路徑含中日韓字元會在 Windows 上執行失敗。自我修復現在會把這些指令正規化成固定的 `~/.claude/` 目標路徑，且這個遷移具備冪等性——指令已經正確時，不會每次重開都重寫 `settings.json` 並多寫一筆重複的自我修復紀錄。

## [0.28.6] - 2026-07-17

### 修正
- **Windows hook 與設定訊息現在使用 UTF-8**：Claude Code 從管道讀取 statusLine 時會保留進度條的 Unicode 字元；在傳統 cp950 主控台中，`--setup`／`--unsetup` 遇到 ✓ 等字元的在地化訊息也不再失敗。
- **Windows 面板控制選單現在能完整顯示，且分組與 macOS 一致**：「更換面板」與「隱藏區塊」會在可捲動選單內就地展開，不再開啟可能被裁切的側邊子選單；面板選單最後只保留「立即更新」，避免重複的更新、位置重設與結束操作。
- **Windows 額度卡片的空白區域現在會拖曳面板而非重排卡片**：Windows shim 只會暫時把非互動式卡片按壓標記為原生拖曳區，保留已儲存的卡片順序，按鈕與連結仍可正常點擊。

### 新增
- **Windows 面板的更換面板按鈕現在會開啟精簡控制選單**：點擊各主題內建的「更換面板」按鈕，會顯示本地化 HTML 覆蓋層，提供面板、可見區塊、重新整理、通知與工作流程控制；僅系統匣使用的更新、位置重設與結束操作不會出現在面板選單。
- **Windows 系統匣面板現在可移動**：無邊框面板頂端拖曳把手與額度卡片空白區都可移動視窗，並使用抓取／抓取中游標；位置會在下次開啟時還原並限制於目前工作區，也可從系統匣選單重設。
- **Windows 系統匣選單補齊每日更新與工作流程控制**：Windows 系統匣現在可開啟 AI 更新日報，並提供 Claude、Codex、Antigravity 的「隱藏區塊」子選單；用量提醒通知沿用與 macOS 相同的跨門檻判斷，也加入「接著上次做」與「省 token 模式」開關。可見區塊的變更會立即注入目前開啟的面板，額度提醒則使用原生 Windows 系統匣通知。僅限 macOS 的 AI 人才市場仍不會在 Windows 出現。

## [0.28.5] - 2026-07-16

### 修正
- **Claude 配額卡片現在會說明為何只用桌面版／背景工作階段的使用者看不到資料**：配額卡片完全依賴 statusLine hook，而 Claude Code 只有在渲染互動式終端機時才會呼叫它。只透過桌面版或其他非終端機介面使用的人永遠不會觸發它，導致卡片即使在 hook 已正確安裝、Claude Code 的對話紀錄持續成長的情況下，仍卡在一句泛用的「找不到狀態檔」訊息。現在卡片會分辨出這種情況——hook 已安裝、對話紀錄持續更新、但狀態檔仍然缺席——並改顯示「需要開一次終端機工作階段來同步」的針對性提示，取代原本只適合「根本沒裝過 hook」使用者看的安裝說明。

## [0.28.4] - 2026-07-16

### 修正
- **Windows 面板的卡片排序現在會跨主題同步**：拖曳額度卡後重載其他主題時，會在注入 state 前重新讀取共用的已儲存排序，因此所有支援拖曳的面板都會使用相同的 Claude、Codex 與 Antigravity 卡片順序。
- **系統匣面板不再於啟動時以空白的白色／深色長方形出現**：pywebview 的 `resize()` 與 `move()` 會以 `SWP_SHOWWINDOW` 旗標呼叫 `SetWindowPos`，而系統匣在面板文件載入完成時就對仍處於隱藏狀態的視窗定位——每次啟動都把尚未渲染的面板硬拉到畫面上。現在改為在顯示視窗前一刻才定位；可見狀態下切換面板後仍會照舊重新定位。
- **重複啟動 Windows 系統匣不再留下空白的白色視窗**：第二個實例會與第一個爭奪共用的 WebView2 使用者資料目錄，其面板因此初始化失敗，並以一個純白長方形視窗殘留在畫面上。系統匣現在會在存續期間持有具名 mutex；再次啟動時會顯示「已在執行中」的提示（隨介面語言在地化）並直接結束。
- **Windows 上兩個 Claude Code 同時刷新時，狀態列不再掉失額度資料**：hook 的檔案鎖在 POSIX 上是阻塞式的（`fcntl.flock(LOCK_EX)`），在 Windows 上卻是非阻塞的（`msvcrt.locking(LK_NBLCK)`），而搶鎖失敗拋出的 `OSError` 被吞掉——導致 `save()` 裡 `rate_limits` 的 carry-forward 讀改寫完全沒有同步保護。Windows 現在會輪詢直到取得鎖（10 秒上限），語意與 POSIX 一致；若該檔案系統真的不支援鎖定，仍退回單靠原子寫入。實測 200 組並行 hook：修正前掉失 `rate_limits` 21 次，修正後 0 次。
- **macOS 上 Claude Code hook 不再直接 crash**：上面那則 Windows 鎖修正引入的常數用到 `errno.EDEADLOCK`，這個屬性在 macOS 上不存在——導致每個 macOS 使用者 import `usage_statusline.py` 就直接失敗。現在改為 `EDEADLOCK` 不存在時退回 `errno.EDEADLK`。

## [0.28.3] - 2026-07-16

### 修正
- **Antigravity 額度探測現在會讀取 Windows CLI 目前的 OAuth 憑證**：舊版 token 檔案不存在或不可用時，usage 會唯讀退回 Windows Credential Manager 的 `gemini:antigravity` 項目。額度請求的 user agent 也會識別實際主機平台，不再一律宣稱是 Darwin/arm64。
- **Windows 搭配 Git Bash 時 Claude Code 額度資料現在可正常收集**：狀態列指令過去寫入 Windows 反斜線路徑；但 Claude Code 偵測到 Git Bash 時會透過它執行指令，反斜線會被當作跳脫字元，導致 Python hook 無法啟動。新指令改用兩種 Windows shell 都可用的正斜線路徑；啟動時的自我修復會遷移既有的 usage 指令，`--doctor` 也會辨識舊格式並提示復原步驟。

## [0.28.2] - 2026-07-15

### 修正
- **Windows 上切換面板不再有變成空白視窗的風險**：切換面板動作過去在 pywebview 的 JS-API 回呼裡同步重新載入文件，可能打斷該次呼叫尚未 resolve 的 JavaScript Promise 回呼，讓 Edge WebView 停在空白畫面。現在會延後到橋接呼叫真正回到 JavaScript 後才重新載入，並加上防重入鎖，快速連點兩下會重新計算目標面板，而不是沿用過期的舊值。Windows 的 PyInstaller 打包現在也會納入 setup 與自我修復流程在執行期會複製的狀態列與 session hook 原始檔，先前遺漏了這些檔案。
- **Windows 系統匣視窗不再無視主題閃白**：pywebview 視窗背景預設是白色，即使目前面板的 CSS 正在渲染深色版本，這個白色仍會從無邊框視窗的圓角、以及任何尚未繪製完成的首畫面透出來。視窗背景現在會讀取系統的淺色／深色主題設定，並對齊面板實際的背景色。

## [0.28.1] - 2026-07-15

### 新增
- **Windows 會自動偵測介面語言**：在沒有設定 `AGENTDECK_LANG`／`TT_LANG`／`LANG` 的情況下，語言偵測過去只會詢問 macOS（`NSLocale`），在 Windows 上永遠退回英文。現在會透過 `locale.windows_locale` 對應 `GetUserDefaultUILanguage()`，因此 zh-TW／zh-CN／ja／ko 的 Windows 介面語言開箱即得到對應的介面語言。環境變數仍有較高優先權。

### 變更
- **mypy 現在也會在 Windows CI job 上執行**：`check-windows` job 過去跳過型別檢查，這正是數個 Windows 限定缺陷（包括系統匣啟動崩潰面）沒被發現的原因。平台條件式的程式碼路徑（`termios`／`msvcrt` 按鍵讀取、`os.getuid`、`time.tzset`、pywebview 的 `Window | None`）現在都有正確型別，讓 `mypy .` 在 macOS 與 Windows 上都乾淨通過。

### 修正
- **Windows 系統匣現在真的能啟動了**：載入系統匣會一併載入 `panels` 套件，而其 `__init__` 會立刻 import 依賴 PyObjC 的 `panels.web_panel`；在 Windows 上這會拋出 `ModuleNotFoundError: No module named 'objc'`，且 `main.py` 的 TUI 後備機制只認得 `wintray` 模組本身缺失的情況，導致視窗版建置無聲無息地結束、畫面上什麼都不會出現。面板註冊表現在改為在 `all_panels()` 內惰性 import `web_panel`（macOS 行為不變），且只要系統匣 import 鏈中任一模組缺失，後備機制都會退回 TUI 並印出缺失模組的名稱。
- **系統匣選單與 JS 橋接不再於啟動時故障**：pystray 會拒絕 lambda 帶有額外預設位置參數的選單動作，因此建立面板切換子選單時會在圖示出現前就拋出 `ValueError`；而 pywebview 會把 `js_api` 物件的所有公開屬性序列化進 JS 橋接，因此把系統匣 controller 掛在上面會沿著 WinForms 視窗物件圖無限遞迴直到達到遞迴上限。面板 id 綁定現在改為 keyword-only，橋接物件也改用私有屬性持有 controller。
- **Windows 上能正確從 POSIX 風格的 cwd 取出專案名稱**：`usage_session_resume._project_from_cwd` 與 `adapters.claude.project_from_cwd` 過去只用 `os.sep` 切割路徑，因此在 Windows 上讀到以正斜線記錄的 transcript cwd（或 `C:/...` 風格路徑）時，會把整條路徑當成「專案名稱」。兩處現在都會在 Windows 上先統一分隔符再切割；POSIX 行為不變，因為反斜線在 POSIX 檔名中是合法字元。
- **測試套件在 Windows 上可收集、可通過**：`check-windows` CI job 自新增以來一直是紅的。五個在模組層級 import PyObjC 相關程式碼的測試模組，現在透過 `collect_ignore` 在非 macOS 平台跳過；原本依賴 `TZ` + `time.tzset()`（Windows 沒有）的時區釘選改為直接釘住換算點；setup-hook 測試不再寫死 `/usr/bin/python3` 與 `/bin/sh`；Codex adapter／一致性測試現在會隔離 `ARCHIVED_SESSIONS_DIR` 與 JSONL 磁碟快取——先前不分作業系統，只要機器上有使用紀錄，就會把真實的 `~/.codex` 歷史洩漏進斷言。
- **編碼過的專案路徑在 Windows 上現在能正確解碼**：`project_from_encoded_path` 過去靠從檔案系統根目錄往下搜尋，把 dash 編碼的名稱還原成真實資料夾，但裸的 Windows `\` 沒有磁碟機代號、永遠比對不到真實路徑，導致解碼一律退回原始編碼字串。現在偵測到編碼名稱以磁碟機代號開頭時會錨定在磁碟根目錄（例如 `C:\`）；POSIX 行為不變。

## [0.28.0] - 2026-07-15

### 新增
- **完整支援 Windows**：`usage` 現在可原生在 Windows 執行，包含 TUI、Claude Code 狀態列 hook 與 Codex 記錄解析。
- **Windows 系統匣 UI**：動態托盤圖示會顯示 Claude 額度百分比；提示文字摘要 Claude 與 Codex 的各視窗。左鍵透過 WebView2 開啟與 macOS 相同的 11 款 HTML 主題面板，右鍵選單可切換面板、重新整理、設定開機自啟、檢查更新與結束。
- **免安裝 Windows 發行檔**：GitHub Releases 現在提供 `usage-windows.zip`，內含解壓即可執行的 `usage.exe`。需要 Microsoft Edge WebView2 Runtime；Windows 10 與 11 通常已內建。

### 變更
- Windows 打包與 CI 現在以 PyInstaller 和 `windows-latest` 產生檢查與發行產物。選用的 `windows` extra 安裝 pystray、pywebview、Pillow；僅限 macOS 的 PyObjC 依賴改由 Darwin 平台標記保護。
- 狀態列 hook 的檔案鎖定與產生的 hook 指令引號已改為平台感知，因此 Windows 與 macOS 都能運作。

## [0.27.4] - 2026-07-15

### 修正
- **四款面板的 Codex 卡不再留空白（並害專案清單被裁切）**：「雲霧觀測」「午夜水族箱」「秒鏡街機」「黑洞視界」這四款面板把每張額度卡都釘死在兩列的固定高度。當 Codex 只回報週限額時，Session 那列雖然正確藏起來了，這四款面板的卡片卻沒跟著縮，而彈窗視窗本身已經先扣掉一列的高度，導致 Codex 卡內出現一塊空白、最下面的專案卡被切掉。現在卡片會跟著缺席的列一起收合，跟其餘五款面板行為一致；兩列都在時的版面完全不變。

## [0.27.3] - 2026-07-15

### 變更
- **產生使用報告快了不少，尤其是重複點擊時**：以前點「今天」「七日」的 HTML 報告，每次都會把所有 Antigravity 對話資料庫、Codex 追蹤紀錄從頭重新開啟解析一次，而且同一批資料在單次報告產生過程中，本地日期與工作目錄對應的專案名稱也會被重複計算好幾次。現在這三處都補上了對應的快取（SQLite 來源用檔案層級快取、單次報告內的重複運算用當次記憶體快取），同一個期間第二次點擊會快上許多，數字結果不受影響。

## [0.27.2] - 2026-07-15

### 修正
- **打開面板不再偶爾卡頓**：原本點選單列圖示的瞬間就觸發資料刷新，刷新結果套回畫面時會跟面板彈出的第一幀搶主執行緒；而且每次打開都把整包狀態 JSON 重新注入面板，即使內容完全沒變。現在刷新改成等面板完全顯示後才開始，狀態內容跟上次相同時直接略過注入（WebKit 行程重載後仍會強制重注，復原不受影響）。

## [0.27.1] - 2026-07-14

### 修正
- **Antigravity 卡不再誤判成額度爆滿**：原本卡片會挑兩個額度群組（Gemini、或 Claude/GPT）中剩最少的那組顯示，導致 Claude/GPT 組的 5 小時額度歸零時，卡片顯示「100% 已用」，即使帳號實際在跑的 Gemini 組明明還剩很多。現在卡片固定追蹤 Gemini 組（只有官方 API 哪天真的沒回傳 Gemini 組時，才退回顯示剩最少的那組）。

## [0.27.0] - 2026-07-13

### 新增
- **「AI 更新日報」**——點下這個選單項目會用預設瀏覽器開啟公開[網頁](https://aqua5230.github.io/ai-updates/)。網頁每天自動更新、涵蓋 Claude Code、Codex、Antigravity 三套工具、保留完整更新歷史；已審核的更新顯示五語白話版，未審核的顯示官方原文。

### 變更
- **HTML 報告移除「AI 工具更新速報」區塊**——該資訊已獨立成上述網頁，HTML 深度報告不再重複刊載。

## [0.26.1] - 2026-07-13

### 修正
- **Codex 卡不再出現無標題的「--」空列**：2026-07-13 白天起，OpenAI 伺服器端的額度回報改成只剩週限額（5 小時視窗消失、CLI 版本沒變），而讀取器是照「欄位位置」硬對映——週數字被塞進 Session 槽、留下一條空列。現在改按視窗長度歸位，官方不再回報的視窗整列隱藏（卡片跟著縮一列），5 小時限額缺席期間選單列的 Codex 百分比改顯示週值。哪天官方把 5 小時視窗加回來，兩列會自動恢復。
- **Antigravity 重置倒數即時遞減**，不再凍結在上次抓到的數字等下一輪刷新。

### 變更
- **Antigravity 額度改為直接向官方額度 API 查詢**：usage 讀取 Antigravity CLI 本來就存在你機器上的登入 token（嚴格唯讀——絕不改寫該檔案），直接查詢官方額度端點，取代原本背景執行 `/quota` 的 CLI 探測。數字約每 5 分鐘刷新（原本 15 分鐘）、倒數精確、不再啟動任何背景程序，且這個呼叫只讀額度資訊——絕不消耗你的模型額度。取用失敗照舊退回快取並掛過期徽章。五種語言 README 的資料來源說明同步更新。
- **閒置磁碟 I/O 更少**：JSONL 掃描快取最多每 5 分鐘落盤一次（結束時補一次收尾寫入）、密集檔案事件合併成單次刷新、四個專案排行窗口改為一趟歷史掃描算完。
- HTML 報告中的 Antigravity token 列改標示「Antigravity」，不再是「unknown」。

## [0.26.0] - 2026-07-13

### 新增
- **Antigravity（Gemini）支援**——usage 在 Claude Code 與 Codex 之外，開始看顧第三套 AI 工具：
  - **每款面板都有額度卡**：Session 與每週限額以第三張卡片進駐 classic 與其餘九款主題面板，各自融入該主題的視覺語言，並帶著跟另外兩套工具相同的過期警示徽章與隱藏開關。
  - **官方數字、不碰 API**：額度是背景定期執行 Antigravity CLI 自己的 `/quota` 指令取得（15 分鐘快取）——跟你自己打指令一模一樣。不刮 OAuth token、不打內部 API。
  - **選單列區段**：Antigravity 標誌與 Session 百分比進駐選單列，還帶著一隻**獅子神獸**——動畫速度跟著 Antigravity 自己的 token 燃燒率跑，鳳凰（Claude）和飛龍（Codex）終於有第三位夥伴。
  - **HTML 報告整合**：本機紀錄中的 Antigravity token 用量納入深度報告。
- **額度卡拖曳排序**：在任何面板按住 Claude／Codex／Antigravity 卡片上下拖曳即可交換順序。排法經過驗證後保存，所有主題共用、重開也記得。

### 修正
- **Antigravity 探測強化**：探測不再被 Antigravity CLI 1.1.1 新增的信任資料夾提示卡住；過期資料的提示文字如實描述探測行為。
- Fuzz 測試改用靜態 import，讓 PyInstaller 能打包解析模組（僅影響 CI fuzzing，與使用者無關）。

### 變更
- README 出貨五種語言（英文、繁中、簡中、日文、韓文），版面同步整理。
- AI Tool Update Digest 更新（Claude Code 2.1.206／Codex 0.144.1／Antigravity 1.1.1）。

## [0.25.4] - 2026-07-11

### 變更
- **AI 人才市場：角色庫全面翻新**——69 個角色的提示詞全部重構（XML 標籤分節、明確工具指引、好壞對照範例），對話中的表現明顯更穩定；角色庫現為 22 包 69 角色。角色內容隨 .app 一起出貨，要拿到這批新內容就是更新到本版。
- **沒在看的時候少輪詢**：選單列彈出面板關閉時，保底刷新計時器從 60 秒放慢到 300 秒，面板一開立即刷新並恢復原節奏。檔案變動驅動的即時更新完全不受影響——釘在選單列的數字一樣即時，省的只是閒置時的 CPU 喚醒。
- **HTML 報告密度微調**：統計磚、表格列、趨勢列排得更緊湊。

## [0.25.3] - 2026-07-10

### 新增
- **省 token 模式在長對話中不再走鐘**：開啟後會多裝一支逐訊息提醒 hook（`usage_terse_reminder.py`，UserPromptSubmit），你每送一則訊息就自動補一行精簡提醒。真實 Claude 對話的 A/B 實測顯示：只靠對話開頭的指示，講到後段回覆會膨脹 +84%（603 → 1108 字元）；加上尾部提醒後幾乎持平（538 → 674），後段回覆少約 40%。既有使用者升級後由自我修復機制自動補裝。僅 Claude Code（Codex CLI 沒有等價的 UserPromptSubmit hook）。

### 變更
- **「精簡模式」更名「省 token 模式」**（五語同步）——名字直接講好處，不再講手段。
- **神獸改為常駐**：鳳凰／飛龍動畫永遠住在百分比旁，「召喚神獸／收回神獸」切換選項移除。

## [0.25.2] - 2026-07-10

### 修正
- **v0.25.1 選單列鳳凰動畫幾乎靜止不動**：該版誤把選單列 5 幀動畫全部換成本來只想給年度 Wrapped 報告卡片用的高解析度圖，5 幀彼此差異太小，播放起來幾乎沒有動態變化。現已把選單列動畫幀復原成原本能正常播放的那組，Wrapped 報告卡片改讀各神獸專屬的獨立 `wrapped.png` 圖檔，兩邊不再共用同一個檔案。

## [0.25.1] - 2026-07-10

### 變更
- **鳳凰神獸圖示畫質提升**：選單列上 Claude 的鳳凰動畫幀原始美術從 54×54 換成 216×216，Retina 螢幕顯示更清晰；template image 的透明遮罩機制不變。

## [0.25.0] - 2026-07-10

### 新增
- **報告可另存 .png 圖卡**：分享對話框在 .html／.csv 旁多了第三顆按鈕，內嵌 html-to-image v1.11.13（MIT 授權）在本機直接把報告畫成圖片——全程離線不連網，且完整套用「隱藏專案名稱」勾選狀態，一鍵就能拿到打碼截圖。

### 變更
- **報告視覺全面改版（暖色玻璃擬態）**：暖墨色底配琥珀／翡翠光暈、毛玻璃卡片疊細噪點質感，強調色改為金／翡翠／珊瑚（取代原本的藍紫）；貢獻熱力圖換成金色系，基準字級放大到 17.5px 並整理大小層級，標題與內文改用 Grenette／Styrene 字型堆疊（未安裝時自動用系統字型，不內嵌、不下載任何字型檔）。
- **分享對話框文案改中性**：「傳給同事 / 主管」五個語系一律改為「分享一份副本」。

### 安全性
- 本輪供應鏈檢查收尾的 CI 強化：為 JSONL 解析器加上 ClusterFuzzLite＋Atheris 模糊測試（基底映像以 digest 釘版）、CodeQL actions 升上 v4、例行 action 升級（setup-python 6.3.0、setup-uv 8.3.2）——dependabot PR 全數合併，兩則 OpenSSF Scorecard 警示已審視處置。

## [0.24.11] - 2026-07-08

### 修正
- **從 0.24.9（含）以前升級後「AI 工具更新速報」整區塊消失**：0.24.10 新增的歷史陣列結構讓 `_normalize_payload` 在讀到升級前的舊格式快取時回傳空陣列（而非 `None`），`load_ai_updates` 誤判成「有效但剛好沒內容」，不會重新向 GitHub 抓取，導致每台裝過舊版的機器都要等快取過期（最長 24 小時）才會恢復顯示。現在讀到舊格式快取會正確判定失效並立即重抓。

## [0.24.10] - 2026-07-08

### 新增
- **「AI 工具更新速報」現在會保留歷史**：以前每次刷新 `ai_updates.json` 都會蓋掉上一期內容，較早的更新就此消失。現在每個工具的更新改存成陣列（新到舊），報告卡片下方新增「查看歷史更新」可展開區塊，較早期別仍然查得到。

### 變更
- **「AI 工具更新速報」內容更新**：Claude Code 2.1.202、Codex 0.143.0-alpha.38、Antigravity 1.0.16（涵蓋 2026-07-01~07-08）。

## [0.24.9] - 2026-07-08

### 修正
- **分析報告偶爾產生失敗，跳出 `ZipImportError: bad local file header`**：`analyzer/reporter.py` 依賴的三個單一檔案模組（`persona_loader.py`、`subscription.py`、`ai_updates_loader.py`）躺在 py2app 既有解壓套件目錄之外，仍會被打包進 `python313.zip`、走 zipimport 載入——跟先前 adapters/analyzer/ui 打包修復要堵住的是同一種失敗模式。已把三個模組搬進 `analyzer/` 目錄，報告流程現在完全不再經過 zipimport。

## [0.24.8] - 2026-07-07

### 變更
- **AI 人才市場角色庫擴充**：內建的 `instate-cli` 已從上游重新編譯，新增 3 個角色——技術文件寫手與 UX 研究員（讓軟體工作室、產品顧問兩包各擴充到 4 個角色）、AI 視覺製作（讓內容創作包擴充到 4 個角色）——並把所有角色的人設名字改成真實歌手的名字（五語言皆同步），方便記憶。usage 本身程式碼沒有變動，純粹是內建內容的更新。

## [0.24.7] - 2026-07-07

### 修正
- **黑洞面板：黑洞被卡片擋到幾乎看不見**：卡片底色不透明度（0.28 → 0.14）跟毛玻璃模糊（4px → 1.5px）太重，把背景 canvas 畫的吸積盤與事件視界整個蓋掉。兩個值調低後，黑洞現在清楚透在卡片後面。
- **午夜水族箱面板：魚跟水母被卡片擋住**：跟黑洞面板同一套修法——卡片底色不透明度（0.22/0.28 → 0.13/0.17）與毛玻璃模糊（12px → 2.5px）調低，水族箱生物看得見、文字仍然好讀。

### 文件
- **README 中英雙語全面翻新**：參考維護良好的開源開發者工具的 README 慣例重新編排，完整盤點現有功能。

## [0.24.6] - 2026-07-07

### 變更
- **AI 人才市場的程式碼審查角色強化**：內建的 `instate-cli` 已從上游重新編譯——程式碼審查角色補上資安／邊界條件檢查清單，並會點出過度設計，直接併入既有角色而不是另開重疊的新角色。usage 本身程式碼沒有變動，純粹是內建內容的更新。

## [0.24.5] - 2026-07-06

### 變更
- **AI 人才市場的角色目錄擴充**：內建的 `instate-cli` 已從上游重新編譯，新增 4 個角色包（12 個新角色）——內容創作者、活動企劃、翻譯在地化、個人理財顧問。usage 本身程式碼沒有變動，純粹是內建內容的更新。

## [0.24.4] - 2026-07-05

### 變更
- **AI 人才市場的角色目錄擴充**：內建的 `instate-cli` 已從上游重新編譯，新增 11 個角色包（33 個新角色）——客服、虛擬助理、電商營運、生涯教練、數據分析顧問、業務、遊戲工作室、人資招募、專案管理、付費媒體、產品顧問——另外也在合約審閱、報稅代辦、設計提案報價這三個既有角色各補上一條法遵警語（未經授權執業／智慧財產權歸屬風險）。usage 本身程式碼沒有變動，純粹是內建內容的更新。

## [0.24.3] - 2026-07-05

### 修正
- **AI 人才市場面板的角色/團隊名稱永遠顯示中文**：`talent_market_bridge.list_state()` 呼叫內建的 `instate-cli` 時沒帶語言參數，即使 CLI 現在已支援五種語言（`zh-TW`/`zh-CN`/`en`/`ja`/`ko`）的團隊與角色名稱翻譯，還是永遠退回預設語系。現在會把 usage 已經偵測到的介面語言傳進去，面板會跟著整個 App 的語言走，不再固定顯示中文。

## [0.24.2] - 2026-07-05

### 修正
- **重開對話時「接回進度」的清單可能混進技能展開的雜訊、還把同一個請求算兩次**：`usage_session_resume.py` 的 `_parse_session` 之前只要是 `type: "user"` 的逐字稿條目就全部當成候選的「最近在忙的」請求，沒檢查 Claude Code 的 `isMeta` 標記，導致技能／指令展開被寫進逐字稿時（例如整份 `SKILL.md` 內容）會被誤當成一筆真實請求。去重邏輯也只跟前一筆比對，同一個請求中間夾了一筆這種注入內容就會被判定成不同筆、重複算，白白佔掉上限只有 3 筆的交接欄位。現在 `isMeta: true` 的條目會直接跳過，去重也改成跟目前為止看過的所有請求比對，不只比對前一筆。（由 @apple8409 於 #46 回報。）

## [0.24.1] - 2026-07-05

### 修正
- **裝置的歷史紀錄裡有查不到價格的 model 時，選單列開啟後可能把一整個 CPU 核心燒滿**：`pricing.py` 幫 model 對應價格時，對每一筆查不到價格的紀錄都會把整張 LiteLLM 價目表從頭掃一遍，而且完全沒有快取「查不到」這個結果——每次刷新都要重新掃描一次同樣查不到的 model（例如非 Anthropic／OpenAI 後端留下的紀錄），這類紀錄一多，一次刷新就要重複掃描上千次。現在這個查詢結果會依價目表版本記憶化，同一個查不到的 model 只需要真的掃描一次。
- **Claude Code 歷史紀錄每次重開機都要重新完整解析**：`history_loader.py` 的單檔解析快取只存在記憶體裡，跟 0.24.0 新增的 Codex 那邊對應快取不一樣，所以每次 app 重啟（包含開機自動啟動）都要重付一次完整解析成本（長期使用的裝置實測要 5 秒以上）。現在跟 Codex 讀取器一樣改成有磁碟持久化。

## [0.24.0] - 2026-07-05

### 新增
- **AI 人才市場**：新增選單列面板，能依情境把一整套 Claude Code 角色人設檔（律師事務所、軟體工作室等）一次安裝進 `~/.claude/agents/`，裝好後在任何 Claude Code 對話裡點名角色就能用。可搜尋或依團隊瀏覽，點進角色可看到完整角色說明與常用任務，並一鍵在新 Terminal 視窗啟動；啟動要用哪個資料夾自己選，不會被悄悄代選。完全本機執行，內建一支小型 CLI，免帳號、不連網。

### 修正
- **長期使用的裝置，選單列刷新可能要花 17 秒以上**：Claude Code／Codex 的歷史紀錄讀取器把解析過的 JSONL 檔案快取在只有 512 筆上限的 LRU 裡，用久了 session 數一旦超過這個上限，每次刷新都會把上一輪才快取好的檔案整批擠掉、重新完整解析一次。現在兩個讀取器都改成從上次確認的位元組位置開始增量解析，不用整份重讀，快取上限也調高到真的裝得下實際使用量；另外也拿掉小神獸動畫每一格都會觸發整個選單列重新排版的一次多餘標題更新。

## [0.23.2] - 2026-07-04

### 修正
- **駭客任務面板的重置倒數與 footer 文字太暗看不清楚**：`--muted` 透明度調高，並加上跟標題同款的淡綠發光，讓重置倒數與速率/狀態這幾行更清楚。
- **黑洞面板的招牌動畫幾乎看不到**：吸積盤場景畫在卡片正後方，卡片 16px 的毛玻璃模糊把整個場景糊成一團光暈；模糊值大幅調輕後，吸積盤、事件視界、粒子流都能清楚透出來了。
- **報紙與 WIN95 面板專案清單最後一列可能被裁掉**：這兩款面板的版面少了其他面板都有的 `flex: none`／`flex: 1` 搭配（用來吸收內容高度變化），顯示 3 個專案時，清單底部（有時連 footer 一起）會被 `overflow: hidden` 悄悄裁掉。已修正版面邏輯，並依實測結果重新校準每款面板的登記高度（WIN95 800→870，其餘兩款在收緊行距後也一併調整）。
- **報紙面板的行距比其他面板都鬆**：進度條高度、行高、卡片內距都調整到跟 classic 相近的比例，不用靠額外留白防裁切，面板本身也不會明顯偏高。

### 變更
- **報紙面板更有「泛黃古紙」的味道**：底色改成更深的琥珀色、加了一個很淡的羅盤浮水印、標題文字改用墨色陰影，外框也換成雙線裝飾框。

### 新增
- **精簡模式現在也對 Codex CLI 生效**：同一顆選單列開關，偵測到機器上有裝 Codex 就順便幫它裝一份對應的 SessionStart hook，用的是 Codex 原生的 hooks 機制（`[features] hooks = true` 加上 `~/.codex/hooks.json` 裡的一筆條目）。不用另開一顆開關——一顆開關兩邊都生效。關閉時只會拿掉 usage 自己裝的那條 hook，`hooks` 這個 feature flag 跟你自己裝的其他 Codex hook 都不會被動到。

## [0.23.0] - 2026-07-04

### 新增
- **精簡模式**：新的選單列開關，讓 Claude Code 整個對話回答更簡短——去掉客套語、重複鋪陳與不必要的過渡句，但程式碼、指令、檔案路徑、錯誤訊息一個字都不會被縮減。完全本機（只是一個 SessionStart hook，不呼叫任何 API）、預設關閉，開啟後會在第一則回覆開頭提一下——跟「進度管家」的招呼合併成一句，如果只開這個就自己說一行。這是一條「風格請求」而不是硬性限制：對話拉得太長的話還是可能慢慢淡忘、飄回 Claude 原本的講話方式，這時候提醒它一次就會恢復。

## [0.22.14] - 2026-07-03

### 修正
- **封存的 Codex 對話可能顯示過期資料**：usage 計算總量時已經有把 `~/.codex/archived_sessions/` 算進去，但沒有監看這個資料夾的變動，所以裡面的內容改變時，選單列可能要等到別的原因觸發刷新才會更新；現在這個封存資料夾已經納入跟即時更新同一套變動偵測。
- **狀態列 hook 失效時不會再一直背景重掃**：當 Claude Code 的狀態列 hook 進入失效（stale）狀態，usage 現在會把「最近有沒有活動」這個檢查短暫快取起來，不再每次輪詢都重新掃一次整個 `~/.claude/projects`。

### 新增
- **本機使用紀錄讀不到時，會出現小提醒徽章**：以前讀取失敗會悄悄沿用上次的資料，畫面上完全看不出異狀；現在「專案用量」卡片會顯示一個簡短提示（滑鼠移上去看詳情），讓你分得出「沒有新資料」跟「哪裡壞了」的差別。

### 效能
- **每次刷新的歷史掃描變快**：以前每次刷新都會對 Claude/Codex 對話目錄重複走訪好幾次（一次判斷有沒有變、每個資料來源各自再走一次）；現在只掃一次、共用結果。

## [0.22.13] - 2026-07-02

### 新增
- **HTML 報告新增「平均每則訊息」KPI 卡**：第六張卡顯示總 tokens 除以訊息數，讓你快速看出每則訊息平均燒掉多少量（含 cache tokens，所以反映的是每則訊息的燒耗量，不是字面上的訊息長度）。

## [0.22.12] - 2026-07-01

### 修正
- **看到未知模型時會立即背景更新價格表**：新模型剛上線時，即使上游價格表已更新，本機 7 天快取仍可能讓模型暫時顯示為 $0.00／未知；現在模型價格 miss 會觸發帶 debounce 的背景刷新，並補上 Claude Sonnet 5 的離線 fallback 價格，讓首次啟動或離線狀態仍能估算成本。

## [0.22.11] - 2026-06-27

### 修正
- **用量圖表依你的本地時間分天，不再用 UTC**：每日／每週／每月彙總原本依 UTC 日曆天分桶，導致本地清晨時段（例如 UTC+8 的 00:00–08:00）的用量被算到前一天；現在分桶前先把時間轉成本地時間，與 HTML 報告一致。
- **被封存的 Codex session 不再被漏算**：現在會連同 `~/.codex/archived_sessions/` 一起掃描（原本只掃 `~/.codex/sessions/`），被封存的 Codex session 仍會計入總量（該資料夾不存在時行為不變）。

## [0.22.10] - 2026-06-24

### 新增
- **「AI 工具更新速報」新增三語、共五語**：速報每則原本只有繁中與英文，簡中／日文／韓文讀者只能看到英文退回版；現在每則都補上簡中／日／韓翻譯，並在各語言保留每個術語的白話括號與生活比喻。速報內容也同步更新到 Claude Code 2.1.187、Codex 0.142.0、Antigravity 1.0.11。

## [0.22.9] - 2026-06-24

### 新增
- **世界盃面板：每隊球員人數會反映用量**：用掉越多 session 額度的一方，場上球員越多（5~8 人）、陣型越往中線壓，與既有的「球往用量高方漂移」吃同一個 session 百分比訊號。

### 修正
- **查無定價的模型顯示「—」而非誤導的 $0.00**：成本欄原本把查不到價格的模型印成 $0.00,看起來像免費而非「未知」;現在 HTML 報告與 CSV 匯出都改顯示「—」。
- **Codex 額度列依時間窗長度標示**：免費方案的 30 天窗不再誤顯示為「Session」——每列標籤改由 Codex 回報的時間窗長度決定（≈ Session／Weekly／Monthly）。
- **世界盃額度進度條完整填滿半邊**：對戰進度條原本用自動邊距把兩隊色條都擠在中線、外端留白,導致 100% 也填不到軌道盡頭;現在每條色條以中線為起點往外撐滿。

### 效能
- **Codex 紀錄解析更快**：未變動的 session 檔不再每次輪詢都重讀,且新增帶版本號的磁碟快取,讓程式冷啟動能重用上次解析結果,不必把所有歷史重新冷掃一遍。

## [0.22.8] - 2026-06-23

### 修正
- **載入失敗的面板不再被卡在錯誤畫面直到重啟**：0.22.7 新增的面板快取會把 `build_view` 回傳的東西原封存起來——包含面板 HTML 讀不到時顯示的 `ErrorPanelView` 錯誤畫面。一旦某次載入失敗被快取住,即使檔案之後恢復,切回該面板仍只會看到錯誤畫面。usage 現在只快取成功建立的網頁視圖;載入失敗的面板照樣顯示錯誤畫面,但不會被快取,下次切換會重新建立,因此一次性的讀取失敗能自行恢復。

## [0.22.7] - 2026-06-23

### 修正
- **切換面板不再閃爍**：原本每次切換都會把網頁視圖（WKWebView）整個丟掉並重載 HTML，在載入完成前露出底層深色背景——看得到的閃爍，且 popover 還會先關再開。usage 現在把每款面板的網頁視圖快取在一個容器視圖裡（用到才建、上限 6 並依最久未用淘汰），切換時只切換顯示／隱藏並重新注入最新狀態，因此先前開過的面板會瞬間重現、不再重載。某面板第一次建立時，會從同色遮罩淡入（首次成功繪製後移除，或 1.5 秒保險逾時後移除）。切換面板時 popover 不再關閉重開。

## [0.22.6] - 2026-06-23

### 修正
- **年度 Wrapped 與 52 週貢獻熱力圖不再因來源紀錄被清除而丟失歷史**：年度視圖原本每次都從硬碟上現存的 Claude Code／Codex 對話紀錄重新計算，因此一旦那些紀錄被輪替清掉，就只能顯示最近約兩個月。usage 現在會維護一份每日帳本（`~/.agentdeck/year_ledger.json`）持續累積——每次重算會把當下可得的每日資料併入（僅當新算出的當日總量不小於既存值才覆蓋，避免某天紀錄被部分清除而使紀錄縮水），並修剪掉 53 週窗以外的舊資料。熱力圖、連續活躍天數、活躍天數與 Wrapped 數字都改從合併後的帳本計算，往後覆蓋範圍會逐步補滿整年。

## [0.22.5] - 2026-06-22

### 修正
- **面板不再因右鍵選單的「Reload」而永久空白**：彈出面板的 HTML 是以 `loadHTMLString`、不帶 base URL 的方式載入，因此 WKWebView 系統右鍵選單的 Reload 會重新載入 `about:blank`，使面板變空白且沒有明顯的恢復方式（#42）。usage 現在會從面板右鍵選單移除導航類項目（Reload／上一頁／下一頁／開啟／下載），且內部重載改為重新注入原始 HTML 而非呼叫 `reload()`——這也順帶修好面板在網頁內容程序被終止後的恢復。

## [0.22.4] - 2026-06-22

### 修正
- **打包後的 .app 產生分析報告不再以「bad local file header」崩潰**：報告相關模組（`analyzer`/`adapters`/`ui`）原本被壓進 app 內的 `python313.zip`、在按下分析報告時才透過 `zipimport` 延遲載入，於是壓縮包裡只要有一個損壞的項目，就會在產生報告當下拋出 `ZipImportError`。現在改讓它們解壓成 app 裡的實體資料夾（py2app `packages`），完全不走 `zipimport`。同時 `python313.zip` 不再夾帶 CPython 測試套件、pytest、setuptools，項目數從 1665 降到 819，也縮小了損壞項目的風險面。此版是 0.22.2 打包報告修復的延伸根治。

## [0.22.3] - 2026-06-22

### 新增
- **狀態列停止更新時主動警告**：選單列的百分比只來自狀態列 hook 寫的檔，萬一那個 hook 被解除（別的工具改寫了 `settings.json`）或停止運作，釘在螢幕上的數字會默默卡住。usage 現在能偵測這情況——當狀態檔超過 30 分鐘沒更新、但你的 `~/.claude/projects` 紀錄顯示近期仍有活動時——跳出可行動的警告，提示你重跑 `--setup` 或重開 Claude Code。最後已知的百分比會保留、絕不偽造，一樣不連任何網路。

## [0.22.2] - 2026-06-21

### 修正
- **打包成 .app 後產生報告不再失敗**：年度回顧的神獸圖（鳳凰／肥龍）原本用原始碼樹的路徑解析，在 py2app bundle 內並不存在，導致產生任何報告都丟 `FileNotFoundError`。現在改用 bundle 的資源路徑解析，並保留原始碼樹路徑作為原始碼／CLI 執行時的後備。

## [0.22.1] - 2026-06-21

### 修正
- **選單列閒置刷新不再被無關的 agent 狀態寫入觸發**：FSEvents 現在只監看 Claude 與 Codex 的用量歷史目錄，不再監看完整資料根目錄；相同的狀態列標題也不會重複觸發 AppKit 排版。

## [0.22.0] - 2026-06-21

### 新增
- **HTML 報告新增「年度回顧」**：兩個一眼看懂的新區塊，把一整年的本機用量濃縮起來。一張 GitHub 風格的 52 週貢獻熱力圖，依每天燒掉的 token 量深淺著色，旁邊標出你目前與最長的連續活躍天數、以及最忙的一天。再加一張「年度回顧」卡，總結你這一年——總 token、花費、活躍天數、最長連續、最常用的模型與專案——並以你最依賴的神獸為你加冕：Claude 用得多是鳳凰、Codex 用得多是肥龍。全部由本機檔案算出，不連網。
- **歷史再龐大，報告依然秒開**：這兩個區塊背後那一整年的資料會快取到磁碟，重複開啟時直接秒回，只有過期時才重算一次——就算你的紀錄極大，報告也開得很快。

## [0.21.1] - 2026-06-20

### 新增
- **HTML 報告新增「AI 工具更新速報」**：報告多一個區塊，把你在用的 AI 工具（Claude Code、Codex、Antigravity）近期更新，用外行也讀得懂的白話整理成一張張卡片（一卡一重點，每張底下保留官方英文原文）。內容從 GitHub 上一個小 JSON 檔抓取，不必更新 app 就會跟著新，也不額外連任何網路。

## [0.21.0] - 2026-06-20

### 新增
- **召喚神獸 — 選單列裡會動的夥伴**：新增「召喚神獸」選單項，在用量百分比旁邊跑一隻白色剪影——Claude 配鳳凰、Codex 配肥龍。token 燒越兇牠跑越快（閒置→暫停、爆量→狂奔），完全由本機燃燒率驅動。預設關閉，開關狀態會記住。一樣不連網。
- **`usage export` 指令**：在終端機直接把用量總計輸出成 CSV。
- **HTML 報告可下載 CSV**：報告的分享對話框現在能把專案／模型分布匯出成 CSV 檔（取代舊的「複製檔案路徑」）。

## [0.20.3] - 2026-06-18

### 修正
- **Fork 後的 Codex 對話不再把父對話歷史重播算成新用量**：Codex 可能在 fork JSONL 內嵌一份 timestamp 被重寫的父對話副本。讀取器現在會比對並排除這段重播，同時保留父對話原始用量與 fork 後真正新增的用量。（#40，@ericweichun 貢獻）
- **Codex reasoning token 不再重複計價**：`reasoning_output_tokens` 已包含於 Codex 的 `output_tokens`，JSONL 與 SQLite 用量讀取器現在只會計算一次輸出總量。（#40，@ericweichun 貢獻）

## [0.20.2] - 2026-06-16

### 修正
- **Codex model 歸屬現在會退回讀取 turn context**：新版 Codex 工作階段可能把 model 記在 `turn_context.payload.model`，但 `state_5.sqlite` 還沒有對應 thread 列。讀取器仍會優先採用 SQLite；沒有資料時，現在會改用 turn context 作為後備，避免成本估算掉成 `unknown` 或 $0，也讓 model 分布保持完整。（#38，@ericweichun 貢獻）
- **有動畫的額度列不再每次面板更新都重跑動畫**：Prism Arcade、Black Hole、Aquarium 等有動畫額度軌道的面板，現在每列只掛載一次，之後就地更新內容，不再每次狀態更新都重建 markup。這會避免正常刷新時 CSS 動畫閃爍。（#39，@ericweichun 貢獻）

## [0.20.1] - 2026-06-14

### 變更
- **脈絡視窗（context）提醒改以「品質」為核心，並提早觸發（≥70%）**：0.20.0 加的這行提醒原本以「省錢／省額度」為訴求，但 Claude Code（與 Codex）在約 80% 都會自動壓縮、加上提示快取讓重送脈絡很便宜，成本訴求其實意義不大。對話變長真正受損的是「品質」——模型在脈絡填滿之前就會開始漏記長內容的中段。提醒因此改在 70% 觸發（趕在有損的自動壓縮之前），並建議由你自己主導：切換任務用 `/clear`，要續做用 `/compact` 保留你選的重點。金額顯示已移除。

## [0.20.0] - 2026-06-13

### 新增
- **狀態列在脈絡視窗（context）吃重（≥80%）時提示 /clear**：當 Claude Code 對話把脈絡視窗塞過紅區，狀態列會補上一行提醒。過了這個點，每一輪都會把沉重的脈絡重送一次，讓每輪更貴、額度燒得更快，而這兩者 `/clear` 都能重置。提示會顯示脈絡百分比，以及（有的話）本次對話花費，五種語言都支援。

### 修正
- **長時間 Codex 對話的 5 小時額度不再顯示過期數字**：額度讀取原本照「日期資料夾由新到舊」掃描、掃到上限就停，但長壽對話會持續往「較舊建立日期」的資料夾追加內容，導致真正最近被修改的檔案被跳過。現在改為把所有可見的工作階段檔案照修改時間排序，選單列永遠反映最新的快照。（#37，@ericweichun 貢獻）

## [0.19.1] - 2026-06-12

### 修正
- **隱藏 Claude Code 區塊後不再冒出設定錯誤**：只用 Codex、把 Claude Code 區塊藏起來的使用者，原本彈窗底部仍會顯示「找不到狀態檔，請執行 `python3 main.py --setup`」，還會跳出「安裝 Hook」按鈕。這兩者都是 Claude Code 專屬的，現在區塊隱藏時會一併隱藏，底部狀態改為中性的「已同步」。（#36，@ilss0902 回報）

## [0.19.0] - 2026-06-11

### 新增
- **隱藏 Claude Code 區塊**：「更換面板」選單新增「隱藏區塊 ▸」子選單，可分別勾選要隱藏 Claude Code 或 Codex——只用 Codex 的使用者現在可以把所有面板主題裡的 Claude Code 卡片、以及選單列上的 Claude Code 百分比一併藏起來（選單列改以 Codex 領頭）。每個面板的「更換面板」按鈕都保證找得到——Claude Code 卡片被隱藏時，按鈕會自動搬到下一張可見的卡片上。（#35，@ilss0902 提出）

### 變更
- **隱藏供應商時，選單列上的百分比也會一併消失**（以前「隱藏 Codex 區塊」只藏面板卡片）。兩者都隱藏時，選單列保留小爪子圖示作為點擊入口。
- **設定選單變短了**：移除「自動檢查更新」這一格——更新檢查預設保持開啟（在 `~/.claude/agentdeck-preferences.json` 關閉仍然有效），兩個隱藏開關也合併進「隱藏區塊 ▸」子選單。

## [0.18.0] - 2026-06-11

### 新增
- **每次開新對話都會附上健檢提醒**：usage 現在會在背景對你的 Claude Code 工作階段紀錄跑一次診斷，發現明顯浪費時，會在進度管家的開場白末尾悄悄補一行提醒。說「看」，模型就會讀完整快照（`~/.claude/agentdeck-diagnosis.json`）並解釋發現的問題與具體建議。同一份診斷看過後 7 天內不重複提醒、診斷有變化時重新出現、快照超過 48 小時則略過。
- **五條診斷規則引擎**（`analyzer/diagnoser.py`）：偵測重複讀同一批檔案、掃進污染目錄（node_modules、.venv、dist…）、工作階段異常膨脹、Bash 輸出過大、重複跑同一條 Bash 指令。發現項目依估算浪費 token 數排序，最值得優先處理的一項永遠放在最前面。
- **每日診斷快照**（`usage_diagnosis_snapshot.py`）：選單列 app 每天在背景更新一次 `~/.claude/agentdeck-diagnosis.json`，確保開新對話時的成本估算永遠是最新的。

### 修正
- **工作階段異常膨脹的浪費估算不再誇大約 9 倍**：引擎原本把異常工作階段的全部 token 都算成浪費，而且一律用 $3/MTok 的完整輸入費率換算。但長對話的 token 大部分是快取重讀，費率只有十分之一（$0.30/MTok），而且工作階段裡做出來的成果本身也不算浪費——只有超出該專案基準線的部分才是。現在依 token 類型分開計費、按超額比例計算（實際資料：$254 → $27）。

## [0.17.1] - 2026-06-10

### 修正
- **蝶類圖鑑面板在無專案時不再跑版**：原本內容垂直置中，沒有專案資料時卡片會飄到彈窗中間、有專案時又跳回去；現在改為頂部對齊（與其他面板一致），由專案卡吸收多餘高度，不論有無專案版面都穩定。

## [0.17.0] - 2026-06-10

### 新增
- **新增「蝶類圖鑑」面板主題**：呼應 Fable 5 發表的藍曬工程藍圖風——深普魯士藍底配青色工程方格，Claude Code 與 Codex 標誌嵌進青色定位框，等寬字工程讀數、四角裁切標記，以及白色技術線稿蝴蝶（畫成工程 schematic：構造圓、中軸線、翼展尺寸標註），會在面板上飄移、拍動翅膀。在「更換面板」裡選用。支援 `prefers-reduced-motion`（減少動態）。

## [0.16.3] - 2026-06-10

### 變更
- **更多面板的專案清單更俐落**：移除駭客任務、報紙、Windows 95 三個面板上多餘的列分隔線——這些面板每個專案本來就有用量條，現在只靠用量條分隔，與預設面板一致。（只靠分隔線、沒有用量條的面板維持不變。）

## [0.16.2] - 2026-06-10

### 變更
- **Homebrew 安裝改用 cask 發佈**：usage 是圖形介面 App，改以 Homebrew 的 cask（給 GUI 應用程式用的格式）發佈後，會直接把 `usage.app` 放進「應用程式」資料夾，不再經過 formula 的重定位／重簽章流程——這也徹底根治了 `usage.app/usage.app` 雙路徑造成的 `Errno::ENOENT` 安裝失敗。安裝指令改為 `brew install --cask aqua5230/usage/usage`；之前用 formula 裝過的人請先 `brew uninstall usage` 再重裝。（感謝 @anatolii-maslennikov-improvado 回報 #34）
- **預設面板更清晰、更俐落**：選單列預設面板的文字改用更銳利的字型平滑與標準字重，專案名次改成實心數字徽章（第一名以綠色標示），選中的分頁改為亮綠、移除多餘的列分隔線，並修正專案 token 數字上緣被切到的問題。

## [0.16.1] - 2026-06-07

### 修正
- **用 Homebrew 安裝不再失敗**：`brew install` 時因為壓縮檔頂層只有單一 `usage.app` 目錄，Homebrew 會自動切進該目錄而找不到要安裝的檔案，跳出 `Errno::ENOENT ... usage.app`。已修正 formula 的安裝路徑，重新安裝即可。（感謝 @teddy123434 回報 #32）
- **從 .app 安裝狀態列 hook 後，Claude Code 啟動不再報錯**：從打包的 .app 安裝時，原本會把 app 內建、離開 app 就無法獨立執行的 Python 寫進 hook 設定，導致 Claude Code 啟動時跳 `Could not find platform independent libraries`、狀態列無法顯示。現在一律改用系統的 `/usr/bin/python3`；先前已經被寫壞的設定，下次啟動或重跑安裝時會自動修正回來。（感謝 @teddy123434 回報 #32）

## [0.16.0] - 2026-06-07

### 新增
- **進度管家交接時會帶出上次未提交的改動**：開新對話時自動交接的「上次做到哪」，現在也會列出上個 session 還沒提交（commit）的檔案改動，不用自己回想。
- **燃燒率預測改用 EMA（指數移動平均）平滑**：「再過多久用完」的預估，從只看頭尾兩點的斜率改為對近期用量加權平均，對突然加速更靈敏、對單點雜訊更穩，預估更貼近當下節奏。

### 修正
- **打包後的 .app 從非終端機啟動不再閃退**：雙擊 .app 或在背景啟動時，會在開啟面板或請求通知權限的瞬間崩潰（`Argument 3 is a block, but no signature available`）。根因是 py2app 只帶了 WebKit／UserNotifications 的裸模組、漏了完整的 wrapper metadata。現在無條件註冊所需的 block 簽名，並讓打包帶齊 wrapper。
- **配額暫時沒資料時不再誤報「額度用完」**：某個額度視窗暫時沒有讀數（例如 Codex 的 5 小時視窗過期）時，原本會被當成「用完」而跳通知，並顯示殘缺的「重置 -- 後恢復」。現在只有真的達 100% 才視為用完。
- **某語系字串格式有誤時不再讓畫面崩潰**：翻譯字串的佔位符若對不上呼叫端的參數，原本會讓該段 UI 崩掉；現在會自動退回英文、再退回原始鍵，不波及其他畫面。

### 變更
- **精簡燃燒率警告文字**：移除警告紅字後面「（比均速快 N 倍／省）」的後綴——它讓整行超出面板寬度。警告現在只顯示「多久用完＋重置倒數」。

### 文件
- **開源準備：新增安全政策與授權標頭**：新增雙語 `SECURITY.md`（漏洞請走私下 email 回報，不走公開 Issue）、為所有 Python 檔加上 AGPL-3.0-only 授權標頭、`LICENSE` 版權行標明維護者的 GitHub 帳號。

## [0.15.14] - 2026-06-07

### 修正
- **進入新資料夾時 Claude Code 配額不再短暫掉成「--」**：開新對話（新 session）後第一次刷新狀態列時，Claude Code 推來的資料可能還沒包含配額；狀態列 hook 原本會把這份不完整資料整包覆寫，洗掉先前有效的配額，畫面就短暫顯示「--」與「請發送一句訊息以同步配額」，直到再發一句訊息才復原。現在寫入前若新資料的配額不完整，會沿用既有的完整配額，不再被洗白。

## [0.15.13] - 2026-06-06

### 修正
- **成本估算在價格更新後會正確重算**：先前用 fallback 價格算過的成本會被寫回並快取在用量項目上，等真實價格抓回來也不再重算，導致成本數字長期偏離（主要影響來源未附成本的項目，例如 Codex）。現在估算不再寫回項目，價格更新後會即時反映。
- **網頁面板注入持續失敗時不再無限重載**：狀態注入若反覆失敗，面板原本會一直 reload 形成循環；現在同一份資料的重載設上限，超過即停手（WebContent 程序真正崩潰時的自動復原不受影響）。

## [0.15.12] - 2026-06-06

### 修正
- **修正 Codex SQLite 連線在讀取後未關閉造成的檔案描述子洩漏（#30）**：讀取 Codex 的 `logs_2.sqlite`／`state_5.sqlite` 時，連線只結束交易卻未真正關閉，長時間執行會累積開啟的檔案描述子。現在每次讀取後都確實關閉連線。
- **Codex 配額刷新改在 history 掃描前套用（#31）**：背景刷新時，Codex 配額結果現在會先同步套用到主畫面，再進行專案 history 掃描，避免畫面短暫顯示舊配額。

## [0.15.11] - 2026-06-06

### 修正
- **網頁面板在背景渲染程序崩潰後會自動復原（#29）**：WKWebView 的網頁內容程序有時會被系統單獨中止，而 app 本體仍在執行，面板就只剩空白／灰窗，得重啟整個 app 才會回來。現在偵測到內容程序中止會自動重載面板，並把上一次的資料重新套用回去復原；JavaScript 狀態注入失敗時也會重載重試。

## [0.15.10] - 2026-06-05

### 新增
- **報告新增「洞察」區塊**：在用量卡片下方，用本機規則自動點出幾條「卡片看不出來」的重點——本期 vs 上期的用量增減、最猛的單一尖峰日、模型或專案占比的明顯轉移、使用節奏，以及一條對應建議。固定最多五行、同一件事不重複。完全本機計算，不連網、不打 API、不讀對話內容。

## [0.15.9] - 2026-06-05

### 修正
- **選單列／報告遇到非英文（中文等）專案路徑時不再讀取失敗**：打包成 app 雙擊啟動時沒有設定系統語系，內部呼叫 `git` 取得專案名稱時會用 ASCII 解讀輸出，碰到含中文／日文／韓文／重音等字元的專案路徑就丟出 `UnicodeDecodeError`。此錯誤影響 `history_loader`／`codex_loader`（即時選單列）與 `persona_loader`（使用習慣），會讓報告的「使用習慣」在「今日」以外的期間空白。現在固定以 UTF-8 解讀 `git` 輸出，任何語言的路徑都正常。

## [0.15.8] - 2026-06-05

### 修正
- **Codex「Session（5 小時）」配額過期時不再空白**：5 小時視窗重置後，原本會顯示空白（`--`），與 Claude 端不一致；現在比照 Claude 顯示為 0%。同時讓終端機指令（CLI）與選單列改用同一個額度讀取來源，兩處數字不再對不上。

### 其他
- `doctor` 新增 Codex 診斷：顯示 session 紀錄最新時間、`logs_2.sqlite` 配額筆數、`state_5.sqlite` 狀態，以及目前 5h／週配額是否有資料，方便排查「抓不到」的原因。

## [0.15.7] - 2026-06-04

### 修正
- **選單列刷新失敗時不再整片變空白（#27）**：接續 #25，把本機專案用量／今日統計／狀態列的讀取移到遠端額度抓取「之前」；遠端抓取失敗時改為保留這些已載入好的本機資料，畫面不再閃成空白。另外系統彈窗（NSAlert）建立或設定圖示失敗時改用安全空殼擋住，不再中斷選單列更新。
- **專案用量「30d」報告對齊滾動 30 天（#28）**：選單列專案用量選「30d」產生報告時，原本會對應到「本月」（每月 1 號至今），與標示的「滾動 30 天」不符；現在正確對應到報告管線的 `last30`（近 30 天）。

### 文件
- 首頁（landing）主題展示圖換新、功能 icon 與英雄橫幅刷新，README 補上面板圖庫。

## [0.15.6] - 2026-06-03

### 變更
- **全新賽博龐克貓 app 圖示**：把先前的青色貓掌佔位圖換成正式的 usage 圖示（賽博龐克風格貓咪）。此版起隨 `.app` 出貨，安裝後 Dock／Finder／選單列都會顯示新圖示。
- **README 改善上手體驗**：(1) 頂部新增「快速上手」段落，把一行 Homebrew 安裝指令提到免捲動就能複製貼上的位置；(2) 文末加上 Star 成長圖表。

## [0.15.5] - 2026-06-03

### 變更
- **選單列改用 Claude／Codex 彩色品牌圖示**：原本選單列用 emoji（🐾 代表 Claude、📜 代表 Codex）標示兩家用量，現在換成 Claude 與 Codex 的官方彩色品牌圖示，深色與淺色選單列都更清楚易辨。

## [0.15.4] - 2026-06-03

### 修正
- **面板載入失敗不再變成一片啞掉的灰視窗**：點開的面板（popover 內嵌網頁）若因故載入不出來，原本只會顯示一片深灰色空視窗、使用者無從得知發生什麼事；現在會改為顯示明確的錯誤訊息與 GitHub 回報連結，並在 debug log（`AGENTDECK_DEBUG=1`）記錄「載入失敗」或「渲染逾時」的線索，方便回報與診斷。

## [0.15.3] - 2026-06-02

### 修正
- **刷新出錯時 Codex 額度不再閃成空白（#25）**：接續 #24，刷新流程後段（讀取歷史用量）若出錯，原本會把 Codex 的 session／每週兩列重設成空白，蓋掉刷新一開始就已經載入好的額度數字；現在出錯時會保留這些已載入的 Codex 額度，畫面不再閃一下變空。

## [0.15.2] - 2026-06-02

### 修正
- **背景刷新更穩定**：檔案變動觸發的刷新一律切回主執行緒處理，並在刷新流程最外層加上保險，避免極少數情況下刷新狀態卡住、之後再也不更新。

### 效能
- **session 變多時刷新更輕**：歷史用量的變動偵測從掃描整個 `~/.claude` 收斂到實際會讀的 `~/.claude/projects`；Codex 最近 session 的列舉改用日期資料夾結構只掃必要範圍（並自動略過 `.DS_Store` 之類隱藏檔），不再每次刷新都掃整棵目錄樹。
- **首次啟動／離線時成本不卡頓**：價格表的網路下載移到背景進行，計算成本時一律先用本機快取或內建預設值，下載完成後再自動刷新一次；長時間開著的 app 在快取過期後也會自行在背景更新。

## [0.15.1] - 2026-06-02

### 修正
- **Codex 額度顯示更即時、更準（#24）**：(1) 選單列的 Codex 額度在每次刷新一開始就先更新，不必等較慢的歷史解析跑完；(2) SQLite 與 JSONL 兩來源改成「逐視窗（5 小時／每週）合併」而非整份二選一，額度剛見底（100%）時不會被舊快照蓋回 80%；(3) 小額用量顯示小數百分比，不再四捨五入成 0%；(4) 刷新間隔改用設定值（原本寫死 300 秒）；(5) FSEvents 觸發的刷新若正忙會排隊而非丟棄；(6) 刷新中途若 Claude Code 端讀取失敗，已先載入的 Codex 百分比會保留，不再閃一下又消失。
- **升級後選單列的「🆕 可更新」標籤不再殘留**：原本清快取只在更新檢查流程內跑，原地升級後標籤會一直掛到重開 app；改成每次計時器刷新都比對已安裝版本，已是最新即清。

## [0.15.0] - 2026-06-01

### 新增
- **配額用量通知（opt-in，預設關）**：用量接近門檻、見底、或恢復時，發一則 macOS 系統通知（「快用完囉 / 額度用完啦 / 額度回來了」）。涵蓋 Claude Code 與 Codex 的 session 與每週兩種額度，每個門檻只提醒一次、重置後自動解鎖再提醒。選單一個開關控制；通知文字走 `i18n.json` 五語系。沿用既有的磁碟用量快照觸發，**不連網、不呼叫 API**。打包版（`.app`）已納入 UserNotifications framework 確保通知可送達。
- **配速指示器**：在「照目前速度，X 後見底」這行燃燒警告後面，補一句你目前比個人均速「快幾倍」或「更省」，一眼看出此刻是不是燒得比平常兇。

### 修正
- **忽略 Codex 回音式的額度查詢（#23）**：某些情況下 Codex 會把先前的額度查詢原樣回拋（echo），舊版會把這些回音也當成新訊息塞進視窗、灌爆顯示。改成辨識並略過回音查詢。

## [0.14.2] - 2026-06-01

### 變更
- **HTML 報告「你的訂閱」與「工具用量」合併為「你的工具」**：原本兩塊分開陳述同一組 Claude Code / Codex 工具，現在每個工具一張卡——方案徽章與訂閱起始日，和占比／tokens／花費並列在同一個共用表頭下，少掉一塊重複資訊。
- **頂部 KPI 卡片重新配比**：TOKENS 欄位拿到最寬，確保完整數字（如 `2,364,752,661`）在任何視窗寬度都不被截斷或溢出；數字改用 `tabular-nums` 對齊更整齊。

### 文件
- **README 重整（中英）**：隱私／系統需求與快速上手置頂、安裝方式三選一對等呈現、精簡功能條列與標點，開發者指南移至 `docs/DEVELOPMENT`。

## [0.14.1] - 2026-06-01

### 修正
- **Codex 額度卡在舊值**：`load_rate_limits()` 原本只要 SQLite（`logs_2.sqlite`）撈到資料就直接回傳，不再比對 `~/.codex/sessions/*.jsonl` 裡更新的 `rate_limits`，導致選單列卡在前一天的舊額度。改成同時讀 SQLite 與 JSONL 兩個來源，依 `updated_at` 挑最新有效的那筆；時間相同時維持原本偏好 SQLite 的行為。

## [0.14.0] - 2026-06-01

### 新增
- **HTML 報告新增「使用習慣」區塊**：純本地、零 API。在分析報告中以滿版 24 小時長條圖呈現你的活躍時段，標出最高峰並附一句白話總結（「你最常在 X 點和 Y 點與 AI 協作」）。資料取自本機 Claude Code 對話紀錄的訊息時間（僅計 user / assistant 訊息），**不讀對話內文**；解析邏輯獨立於 `persona_loader.py`，附 300 秒 TTL 快取。
- **Codex 卡片「資料過期」提示**：當本機 Codex 用量快照超過 15 分鐘，classic 面板的 Codex 卡會顯示「約 N 分鐘前」標籤與一個 ⓘ 說明氣泡。Codex 不像 Claude Code 有即時回報的狀態列 hook，其用量來自偶爾才寫入的 session 紀錄、可能落後實際帳號；氣泡同時說明「維持離線是為了不多耗你的 token」。資料取自既有 `rate_limits.updated_at`，**不連網、不呼叫 API**。

## [0.13.0] - 2026-05-31

### 新增
- **「進度管家」功能（Progress Concierge）**：純本地、零 API，選單名「接著上次做」。開新 Claude Code 對話（`startup` / `/clear`）時，自動把上次的進度交給 AI——不用再跟它重講一次。選單一個開關（預設關、opt-in），啟用後安裝 Claude Code 的 SessionStart hook（`usage_session_resume.py`，stdlib-only、可於 macOS 內建 Python 3.9 執行）：讀出該專案上一個 session 的「你上次的請求 + 完成的 commit + 未完成待辦（若有用 TodoWrite）」，組成接續提示詞注入新對話開場，並請 Claude 第一句回「🐾 已接回上次進度，繼續吧！」讓你知道已生效。文案走 `i18n.json`（安裝時寫入 sidecar 供 hook 讀，維持單一來源）；`setup_hook` 負責安裝/移除/備份/self-heal。滑鼠停留選單項顯示完整說明。
- **專屬 App 圖示**：以自製圖示取代 py2app 預設的火箭圖；NSAlert 對話框也改用品牌圖示（透過 `setIcon_`）。

### 變更
- **選單瘦身**：9 個面板主題收進「面板主題」子選單，選單不再被長長一排佔滿。

### 修正
- **大規模健壯性硬化**：系統性強化所有「讀使用者磁碟檔」的入口，對抗壞 UTF-8、壞 JSON、型別漂移（數字字串、非 dict、非 str 欄位）——涵蓋 `setup_hook`、`codex_loader`、Codex / Claude / rate-limit adapter、statusline、history loader、subscription 讀取與 JWT 解碼、tips loader。
- **WebKit 面板 fallback**：修正 `loadBundle` fallback 路徑未註冊 `evaluateJavaScript` block 簽名的問題。

## [0.12.1] - 2026-05-29

### 變更
- **HTML 報告載入器加上檔案快取**：`adapters/claude.py` 與 `adapters/codex.py` 補上以 `mtime`+`size` 為鍵的 LRU 快取（與 `history_loader` 一致），產生報告時不再每次重新解析整批 JSONL；Codex 端的 `load_entries` 與 `load_rate_limits` 共用同一份快取。整檔級的 `OSError` / `PermissionError` / `sqlite3.Error` 現在會在 `AGENTDECK_DEBUG=1` 時輸出到 stderr（逐行的 `JSONDecodeError` 維持靜默）。
- **mypy `--strict` 全面覆蓋**：移除 `adapters/`、`analyzer/`、`ui/`、`usage_cli.py` 的 mypy 排除設定（約 35% 程式碼的型別盲區），補齊泛型參數與函式型別標註，`_group_by_agent` 改用 PEP 695 型別參數。`mypy --strict` 現涵蓋全部 70 個原始檔。
- **`adapters/claude.py` 三個跨模組函式改為公開 API**：`get_claude_dirs`、`extract_project_from_dir`、`parse_jsonl`（原為底線私有），並移除 `analyzer/reporter.py` 對應的 `# type: ignore[attr-defined]`。

### 修正
- 拔除 mypy 排除後抓出並修正數個潛在問題：`adapters/claude.py` 快取改動殘留的 `parsed_entries` 重複標註、`analyzer/reporter.py` 把 `agent` 迴圈變數重用為兩種型別（內層改名 `agent_totals`）、`menubar.py` 一個多餘的 `cast`。

### 測試
- 新增 `_apply_sort` 對 `"time"` 排序鍵（對應 `None`、由各指令自行處理）分支的測試。
- 新增 i18n key parity 測試：斷言 `i18n.json` 五個語言區塊的 key 集合一致，漏翻譯會在 CI 直接失敗，而非默默回退英文。

## [0.12.0] - 2026-05-29

### 新增
- **HTML 報告「你的訂閱」區塊**：自動從本地 OAuth 帳號檔偵測 Claude（方案＋訂閱起始日）與 Codex（ChatGPT 方案＋訂閱起始日）。只讀取方案名稱與訂閱日期，不觸碰 token、email 等機密欄位。分享報告時，訂閱日會隨「隱藏專案名稱」一併遮罩。新增 `subscription.py` 模組與對應測試。
- **HTML 報告專案佔比圓環圖**：以純 SVG（零外部依賴）呈現各專案 token 佔比，前 6 大專案分色、其餘併為「其他」，中心顯示總量。
- **HTML 報告「Claude vs Codex」對比區塊**：把原本已在 `build_report_data` 計算、卻從未顯示的 per-agent 用量（token／占比／成本）實際呈現在報告中。

### 修正
- **報告成本重複計算**：`build_report_data` 原本先全量加總一次成本、迴圈內又逐筆重算，資料量大時形同雙倍計算；改為僅在迴圈內單次累加。
- **報告「複製指令」按鈕的重複剪貼簿程式碼**：tip 複製鈕改用既有的共用 `copyText()`，移除重抄一份的舊瀏覽器備援邏輯。
- **台幣匯率硬編碼**：報告中 USD→TWD 的估算匯率抽成具名常數 `_USD_TO_TWD` 並加註說明（僅供顯示估算，非即時匯率）。

## [0.11.19] - 2026-05-29

### 新增
- **「隱藏 Codex 區塊」選單開關**：menubar 多了一個「隱藏 Codex 區塊」選項，可把所有 9 個 HTML 面板裡的 Codex 卡片收起，popover 高度也會依每個面板的設定縮減。設定透過 `NSUserDefaults` 持久保存，重啟後仍有效。五國語言 i18n key 同步補上。（PR #19，感謝 @RayCHWong 第一次貢獻）

### 修正
- **`HTMLPanel.codex_card_height` 改為強制 keyword-only、無預設值**：之前該參數有 `192.0` 預設，新增面板若忘了在 `panels/__init__.py` 設高度，會默默使用預設值；該面板的 Codex 卡片高度跟其他面板對不齊但完全不會報錯。現在改成 `*, codex_card_height: float`（無預設、強制 keyword 傳入），漏設 import 階段就會 `TypeError`。9 個既有面板已全用 `codex_card_height=...` 形式呼叫，不受影響；新增 `test_html_panel_requires_explicit_codex_card_height` 鎖定契約。

## [0.11.18] - 2026-05-28

### 變更
- **狀態列進度條外觀更新**：進度條字符從「█░」改成「■□」（黑底實心方塊／白底空心方塊），顏色從標準 ANSI 綠／黃／紅（32／33／31）換成 256 色青綠（42）／暖橘（214）／暗紅（160），讓 50% 臨界附近的色差更明顯，掃一眼就分得出安全／警告／危險三段。改動侷限在 `usage_statusline.py` 的 `progress_bar()` 與 `color_by_pct()`；HTML 報告與 TUI 進度條不受影響。

### 文件
- **繁體中文預設面板截圖更新**：`docs/繁體中文面板.png` 換成包含近期 UI 改動的版本（新「報告／終端」切換按鈕、per-project 成本顯示、底部 attribution 等）。

## [0.11.16] - 2026-05-27

### 修正
- **Codex 用量區塊在連續開短 session 時整段顯示 `--`**：`codex_loader.load_rate_limits()` 透過 `_recent_jsonl_files()` 只取最新 5 個 jsonl 找 rate_limits。Codex CLI（觀察到的版本 0.134.0）在「短 session」或「被中斷的 session」會寫 `payload.rate_limits == null`；只要最近 5 個 session 剛好全是這種情況（連續跑幾個 `codex exec`、Ctrl-C 中斷等），上一個真正有資料的 session 就會被擠出 lookup window，popover / TUI 整段 Codex 用量都顯示 `--`。掃描範圍從 5 提高到 30、覆蓋 1~2 天 typical 使用範圍；找到第一筆非 null 仍 early-return，`primary.used_percent` / `secondary.used_percent` 解析路徑不動。Codex CLI 0.134.0 新增的 `limit_id` / `limit_name` / `credits` / `plan_type` / `rate_limit_reached_type` 欄位刻意不解析（UI 沒用到）。新增 3 個測試覆蓋「前 5 個 null 第 6 個有效」「全 30 個 null 回 None」「挑最新有效」三種 case。

### 修正
- **含 dash 連字號的 Claude Code 專案名解碼修正**：`history_loader._project_from_path` 之前的解碼邏輯把目錄名所有 `-` 全換成 `/`，例如 `Desktop-claude-tutorial-video` 變成 `/Desktop/claude/tutorial/video`，路徑不存在 → `resolve_project_name` 走 fallback 取最後一段 → 專案被誤標為 `"video"` 而不是 `"claude-tutorial-video"`。現在先試「全 slash」候選，不存在則對 path segments 做 DFS 嘗試合併連續段、用 fs 上實際存在的目錄定錨；都找不到時保留原 dash 形式（`plain-project` → `plain-project`）。多數情境下 JSONL 內的 `cwd` 欄位已經會覆寫 project name，這條修正主要保護沒有 `cwd` 欄位的舊 entry。
- **TUI 語言偵測統一走 `usage_lang.detect_lang`**：先前 `tui.py` 自寫一份偵測，只認 zh / en（簡中、日韓全部被當英文），且完全沒讀 `AGENTDECK_LANG` / `TT_LANG` / `LANG` 環境變數。結果同一台機器 menubar 顯示日文、TUI 顯示英文。現在 TUI 跟 menubar 共用同一個 `detect_lang()`，五國語言一致。

### 內部改進
- **history / codex loader cache 加 LRU 上限**：`_file_cache` 與 `_jsonl_cache` 之前是無上限的 module-level dict，menubar app 駐留越久、`~/.claude/projects/` 與 `~/.codex/sessions/` 累積越多 jsonl，parsed `UsageEntry` list 全卡在記憶體永遠不釋放。改用 `OrderedDict` + 各自 512 entry 上限；cache hit `move_to_end` 標 LRU、insert 滿了 `popitem(last=False)` evict 最舊。mtime/size 失效邏輯不動、codex_loader 的 `entry.model` rebind 也保留。

### 開發
- **測試覆蓋大幅擴張**：`setup_app` / `ui/tables` / `usage_cli` 三個原本欠覆蓋的模組補上單元測試，整體測試數從 234 增加到 363。沒有改動 production code。

## [0.11.14] - 2026-05-27

### 修正
- **升級後底部狀態列不再殘留舊版本提示**：`usage_statusline.py:_read_update_hint` 只比較快取裡的 `current_version` 與 `latest_version`，沒對照「現在實際在跑的版本」。menubar app 又會在 24 小時冷卻期間直接 return、不更新快取，導致使用者已經升到 v0.11.13 卻一直看到「v0.11.5 可更新」直到冷卻結束。現在 `_check_update_in_background` 啟動就先把目前版本寫回快取，若已追上 `latest_version` 就把它一起拉平，badge 立刻消失。

### 變更（社群 contributor 修補）
- **Codex 用量改用 delta 桶計算（@ericweichun, #11）**：`analyzer/reporter.py` 的 fast path 之前自己 parse Codex `.jsonl` 拿 cumulative snapshot + session-start 時間戳，跟 popover 用的 `codex_loader.load_entries` 走兩條路、結果會分歧。現在 reporter 統一走 shared loader，token_count delta 按 event timestamp 入桶，今日/本週/本月報表跟 popover 完全一致。新增跨日 cumulative session 測試確保只計當日 delta。
- **All Time 報表跟著 project range 一起切換（@ericweichun, #15）**：v0.11.6 重整 analyze bridge 時漏掉 All Time 這個區段，使用者點 All Time 看到的是 720h 快取資料而非真正全期。現在 `_analysis_period_from_project_range("all") → "all"`，project 資料載入改 `hours_back=0` 真的拉全部。9 個 panel HTML 都加 `projectRange === "all"` 分支；五語 i18n 補齊 `project_range_all`。
- **手動重整按鈕在 busy 期間改成排隊（@ericweichun, #12）**：之前 refresh 正在跑時再按一次會直接被丟掉。現在改成排隊一次，refresh 完成的 finally block 依序：先 `codex_model = result.get("codex_model", "unknown")`、再注入 web 語言、再清 busy 旗標、再 drain 一筆 queued refresh。
- **setup 指引改為 agent-neutral（@ericweichun, #16）**：之前 setup 按鈕只看 `~/.claude/` 存不存在當顯示條件，Codex-only 使用者看不到。現在改成「status-line target 任一存在即可」（`~/.claude/` 或 `~/.codex/config.toml`），既有 `setup_hook.setup()` 路徑已會自動偵測 agent。README（繁中 + 英文）同步改成 agent-neutral 措辭；補齊 ja/ko `hook_not_installed` 翻譯。

## [0.11.13] - 2026-05-27

### 變更
- **拿掉 popover footer 的 Codex 模型顯示**：v0.11.6 加進去的「· 模型: gpt-5.5」拼接（`menubar.py:868-870`）會讓使用者誤以為「現在這一秒正在用 gpt-5.5」，但實際語意是「Codex 最近一個有 rate_limits 紀錄的 session 用的模型」——可能是好幾小時前。在沒有時間戳脈絡的情況下，這個資訊「看得到但不知道怎麼用」，純粹噪音。TUI 那邊的 model 顯示（`ui/tables.py:818,857`）脈絡不同（active session 區塊內 / idle panel），保留不動。`model_label` i18n key 與 `CodexRateLimits.model` 欄位皆保留，僅移除 popover footer 的拼接。

## [0.11.12] - 2026-05-27

### 變更
- **hook 自癒：壞了自己修，使用者無感**：每次 usage 啟動會跑一輪 `setup_hook.self_heal()`，在三種「明確安全」的情境下默默修復：(1) 首次安裝（`is_setup()==False` 且 settings 沒有 `statusLine` 鍵）→ 呼叫 `setup()`；(2) hook script 版本過舊（`needs_update()==True`）→ `update_hook()`；(3) settings 指向的 hook 檔案不存在但 state 為 `us-direct`/`us-forwarder` → 重新 `_copy_hook_script()` + `_copy_forwarder_script()`。state 為 `external`/`legacy-tt` 時三段都跳過（不會默默覆蓋第三方工具）。每筆動作寫入 `settings["usage"]["selfHealLog"]`（FIFO 20 筆）。失敗全 swallow，僅 `AGENTDECK_DEBUG=1` 時印 stderr。
- **共存模式提示整合**：偵測到外部 statusLine 工具時跳一次 NSAlert 兩按鈕（「啟用共存模式」/「保留現狀」），按任一鍵後寫 `settings["usage"]["forwarderModePromptDismissed"]=True` 永不再跳。取代原本 `main.py:health_check()` 的三按鈕修復對話框；舊的「稍後 24h 冷卻」機制移除。舊使用者若已選過「不要再問」會被視為未 ack，更新後會再跳一次（按一下即解決）。
- **`--doctor` 隱藏 CLI 指令**：`python3 main.py --doctor` 印純文字診斷報告（全英文，方便 GitHub issue 搜尋），包含 hook state、版本、script 檔案狀態、status file mtime、外部 hook 偵測（識別 `ccusage` / `lord-kali` 關鍵字）、forwarder prompt ack 狀態、最近 5 筆 self-heal log、Codex sessions 掃描數。`argparse.SUPPRESS` 隱藏於 `--help`，預設不打擾一般使用者。新增 `doctor.py` renderer。

### 變更
- **本週燒率警告不再被瞬間高使用激動**：之前用最近 10 分鐘樣本線性外推到整週剩餘額度，使用者跑一個大 prompt 就會看到「剩 8 小時用完」之類嚇人數字，但其實休息一下警告就消失。本週警告現在改看 30 分鐘窗口、要求至少 30 分鐘樣本跨距，需要使用者**持續高燒率半小時以上**才會觸發；session 警告維持原本 10 分鐘窗口（session reset 較頻繁，不能太嚴）。`burn_rate.ROLLING_WINDOW_SECONDS` 從 15 分鐘拉到 60 分鐘讓樣本能保留更久。
- **燒率警告文字明說「按目前速度」**：5 國語言的警告文字統一加上「按目前速度 / At current pace / 现在のペース / 현재 속도」，把「這只是瞬間外推、不是穩定預測」的責任明說推給使用者，不再讓人誤以為系統在預言未來。

## [0.11.10] - 2026-05-27

### 修正
- **「開機啟動」開關立刻生效，不用重開機**：`login_item.enable()` / `disable()` 現在會在寫/刪 `~/Library/LaunchAgents/com.lollapalooza.usage.plist` 之外，呼叫 `launchctl bootstrap gui/<uid> <plist>` / `launchctl bootout gui/<uid>/<label>`，讓 launchd 當下就知道狀態變了。先前只動 plist 檔，launchd 守護程式不會接到通知，使用者點完開關要等下次重開機才會生效，關掉時還會留下 KeepAlive 孤兒程序清不掉。`launchctl` 的「已 bootstrapped」(exit 17) 與「未 bootstrapped」(exit 113) 視為成功；其他失敗只記 warning，plist 操作結果不受影響（簽名維持 `() -> None`）。

## [0.11.9] - 2026-05-27

### 修正
- **TUI session 表遇 `cost_usd=None` 不再崩潰**：`ui/tables.py` 的 `_fmt_cost` 簽名擴成 `float | None`，Codex 端可能寫入 None 的紀錄現在會顯示 `--`，與 popover 側 `panels/web_panel.py` 行為一致。先前直接 `>=` 比較會丟 `TypeError`，整張表渲染失敗。
- **更新檢查支援預發布版號**：`update_checker._parse_version` 改用 regex 切預發布後綴，`0.11.0-beta.1` / `0.11.0+build.5` 不再回 `None`、不再讓 `compare_versions` 報錯，beta tester 也能正常收到更新提示。沒有新增任何套件依賴。
- **離線時退回過期 pricing 快取**：`pricing.py` 的 fallback 順序改成 fresh cache → 線上抓取 → stale cache → 硬編 fallback。先前快取過 7 天又斷網會直接掉到硬編值，導致成本估算大偏移；現在會優先用過期但真實的歷史快取。

## [0.11.8] - 2026-05-27

### 變更
- **git worktree 自動合併到主專案**：在 worktree（同一個 repo 的副本資料夾）內跑 Claude Code 或 Codex 時，HTML report 與 TUI 排行不再把 `usage` 與 `usage-fix-bug` 算成兩個專案，而是合併歸到主 worktree 的資料夾名底下。新增 `project_resolver.py` 共用模組（純 stdlib、3 秒 timeout、查不到 git 就退回原本的 basename 行為），`history_loader.py` 與 `codex_loader.py` 統一走它。第一次升級看到歷史排行數字合併屬於預期行為。

## [0.11.7] - 2026-05-27

### 變更
- **pricing 快取改放在 `~/.agentdeck/`**：把 LiteLLM 計費快取從 `~/.claude/pricing_cache.json` 搬到 `~/.agentdeck/pricing_cache.json`，符合「usage 自己的狀態走自己的目錄」原則；舊路徑保留唯讀 fallback，遷移無感。感謝 @ericweichun。

### 修正
- **`usage report --help` 與未知參數行為明確化**：先前 CLI 子命令對未知參數沉默忽略、`--help` 仍會跑 agent 偵測；現在 `--help` 直接回幫助文字並結束，未知參數明確報錯。感謝 @ericweichun。

## [0.11.6] - 2026-05-27

### 新增
- **Codex 模型顯示在 popover footer**：底部現在會顯示目前偵測到的 Codex 模型；沒有資料時顯示 `unknown`，避免空白狀態讓人誤以為讀取失敗。

### 變更
- **分析報告期間跟隨 Project Usage 範圍**：「分析報告」按鈕現在會依照 project range 切換輸出區間，1d 對應 today、7d 對應 week、30d 對應 month；不新增 UI，沿用現有範圍控制。

### 修正
- **日文 / 韓文 Codex 模型標籤補完**：補上 `model_label` 的 ja / ko 翻譯，讓 footer 的模型資訊在日韓介面不再空白。

### 效能
- **Codex today / week / month 報告改走尾端掃描**：session 很多的使用者按報告時不再需要等待完整歷史掃描，today 報告從約 7 秒降到 0.03 秒等級，week / month 也受益於相同路徑。

## [0.11.5] - 2026-05-26

### 新增
- **「終端」按鈕開啟狀態變色**：之前只有勾勾「終端 ✓」表示 statusLine 開關狀態，現在按鈕底色也會跟著變（每個面板用自己的主色），一眼看出開還是關。

### 變更
- **按鈕名稱對非工程師更直觀**：「分析」→「報告」、「CLI」→「終端」/ Terminal / ターミナル / 터미널 / 终端，五國語言同步。
- **所有按鈕都有 hover 反饋**：原本只有「立即更新」滑鼠移上去會變色，「結束」「更換面板」「今日」「報告」「終端」全沒反應像 disabled。現在 hover 都有對應視覺回饋，強度按 primary > secondary > switch 階層遞減。
- **classic 面板大幅視覺精修**：往「macOS 系統工具」風格調 —— 卡片圓角 18→8、間距收緊、進度條加 inset 軌道凹陷感與外發光、排行榜加相對佔比比例條（前 3 名比例橫條，第一名強調）、底部狀態變 chip pill、左邊加品牌色細條、brand icon 加底色與光暈。
- **6 個面板套同樣 UX 三件套**（matrix / win95 / newspaper / aquarium / cloud_observation / prism_arcade / black_hole）：比例條、終端開啟變色、按鈕 hover；各面板完整保留自己原本的主題視覺（駭客綠 / 像素 / 報紙 / 水紋 / 雲 / 彩虹 / 橘漸層）。
- **landing page panel 展示從 6 個擴成 9 個**：新增 aquarium / prism_arcade / black_hole 三個；classic 改用專屬截圖（之前借用 popover.png）。
- **更新 9 個面板的中英文截圖**：README 與 https://aqua5230.github.io/usage/ 上的展示截圖全部換成最新版。

### 修正
- **分析報告語言跟隨 menu bar 浮窗**：按下「報告」時 HTML 報告改用 menu bar 目前語言，避免 LaunchAgent 未設 `LANG` 時 fallback 成英文。
- **切換面板時重新定位已開啟的 popover**：popover 開啟狀態下切 theme/panel，先關舊 popover、重建內容尺寸再顯示，避免短暫排版錯亂。
- **Codex 專案用量與分析報告統一算法**：同一個 Codex session 出現在多個 JSONL 檔時改選較新的 cumulative token entry；分析報告改共用 `codex_loader.load_entries()`，Project Usage 也納入 Codex session。Project Usage 的 Today 與底部 Today 同步用本地日曆日，底部 Today 不會在呼叫端已提供 Codex entries 時重複載入。
- **9 個面板「專案用量」標題不再被按鈕擠斷**：classic 與 matrix 由 @ericweichun 補上（#9），這次補完剩 6 個面板（win95 / newspaper / aquarium / cloud_observation / prism_arcade / black_hole），全部改成 2 列 grid 版型（icon+標題在上、三顆按鈕等寬排在下），配合英文「Project Usage」與日韓較長字串。
- **macOS 開啟分析報告改用 `/usr/bin/open`**：以前 `webbrowser.open()` 走 `file://` URI 對含空格或中文字路徑可能失敗，改用 `/usr/bin/open` 更穩。感謝 @ericweichun（#9）。
- **matrix 面板 footer 被截**：加 ASCII 邊框與雨滴背景後內容變高，預設 panel height 812 裝不下「立即更新 / 結束」按鈕。改成 880。
- **win95 / newspaper 面板「重置 X天 X小時」貼下邊框**：win95 panel height 768 → 800、newspaper → 850，並對 Claude/Codex 卡的 `.row:last-child` 加 padding-bottom 緩衝。
- **4 個 grid 面板（aquarium / cloud_observation / prism_arcade / black_hole） Projects row 排版重構**：原 row 是有 border 的小卡片設計跟新加的比例條跨欄行為打架，改為 row 之間用 border-top 分隔（同 classic 風格），保留各面板主題色在 rank chip 與背景。同時拆掉這 4 個面板的比例條（grid + row 卡片化 + bar 跨欄三者本質衝突，ROI 過低），其他 4 個面板（classic / matrix / win95 / newspaper）的比例條保留。

## [0.11.4] - 2026-05-25

### 新增
- **statusLine 顯示「可更新」提示**：menubar 跑 update check 後會把結果寫進 `~/.claude/agentdeck-preferences.json` 的 `last_update_check`；statusLine 讀這個檔，發現有新版時在 model 行末顯示 `🆕 vX.Y.Z 可更新`（青色）。尊重「跳過此版本」設定，cache 超過 30 天視為過期不顯示。新增五語言翻譯 `update_available_suffix`（zh-TW「可更新」/ zh-CN「可更新」/ en「available」/ ja「更新あり」/ ko「업데이트」）。

### 變更
- **statusLine 對話窗格式調整**：「對話窗(1.0M):[bar]」改為「對話窗:[bar] 15% / 1.0M」—— 容量上限從中間括號移到尾巴跟百分比並排，讀起來更像「15% of 1M」。
- **statusLine fast mode 顯示反轉**：以前 on/off 都顯示標籤（`⚡快速` / `/nofast`），改為只有開啟才顯示 `⚡快速`，關閉不顯示 —— 像家裡的冷氣指示燈，亮燈即表示「在運作」。
- **statusLine 百分比跟進度條同色**：之前百分比都是灰白，現在跟進度條同色（黃 / 綠 / 紅）—— 一眼看數字就知道警示級別。
- **statusLine 「(剩 X 時間)」亮度提升**：之前用 ANSI dim 在深背景下太暗，現在拿掉 dim 用正常亮度，仍靠括號表達「補充資訊」。

## [0.11.3] - 2026-05-25

### 修正
- **CLI 讀取型命令會偷偷改使用者設定**：`usage daily` / `report` / `sessions` / `dashboard` 等只讀命令會無條件呼叫 `setup()` 或 `update_hook()`，每次跑都可能改到 `~/.claude/settings.json` 或 `~/.codex/config.toml`。修正後只有 `setup` / `unsetup` 才會寫使用者設定；其他命令在 hook 未安裝時改顯示一行提示「Hook 尚未安裝。請執行：usage setup」。
- **Opus 4.6 / 4.7 離線冷啟動成本估算低 3 倍**：`pricing.py` 的 fallback 表把 Opus 寫成 `5e-6 / 25e-6`（input / output per token），Anthropic 官方是 `15e-6 / 75e-6`。受影響條件：沒有 pricing cache 且 LiteLLM 線上 fetch 失敗的離線冷啟動；連線正常或已有 cache 的使用者不受影響。
- **`adapters/codex.py` sqlite connection 漏關**：`_load_thread_models()` 用 `try / except` 包，但 `conn.close()` 在 `execute().fetchall()` 之後，中間任何例外都會留下未釋放的連線。改用 `contextlib.closing()` 確保必定釋放。
- **`~/.codex/config.toml` 寫入中斷會留下 truncated TOML**：`setup_hook.py` 的 `_setup_codex` / `_unsetup_codex` 用 `write_text()` 直接覆寫，setup 過程被 crash / kill 會壞掉 Codex 設定檔。改成 `mkstemp + os.replace` atomic write，並與 Claude settings 共用同一個 module-private helper。

### 變更
- **`analyzer/cost.py` 退場**：原本是 `pricing.py` 的劣化複製品 —— 寬鬆雙向子字串模型比對會誤配、無 cache TTL、SSL 憑證錯誤時自動關閉驗證重抓（對成本資料是安全風險）。`analyzer/{aggregator,blocks,reporter}` 改用 `pricing.calculate_cost`；後者改接 `typing.Protocol`，同時支援 `history_loader.UsageEntry` 與 `adapters.types.UsageEntry`。整體淨減 76 行重複實作。

## [0.11.2] - 2026-05-25

### 修正
- **`usage_cli.py` 第一次執行必 crash**（感謝 @will30-blockchain 的 [#7](https://github.com/aqua5230/usage/pull/7)）：`setup(auto=True)` 傳了不存在的參數給 `setup_hook.setup()`，導致 fresh 安裝或 `unsetup` 後第一次跑 `usage_cli.py` 就噴 `TypeError`。已裝過 hook 的使用者不受影響。修正：拿掉多餘的 `auto=True`。

### 效能
- **JSONL 增量解析**：`history_loader` 與 `codex_loader` 新增 module-level mtime+size 快取，僅在檔案內容變動時重新解析，大幅減少每次 UI 刷新的磁碟 I/O。
- **Hook 並行轉發**：`usage_statusline_forwarder` 改用 `ThreadPoolExecutor` 同時執行所有 hook，單一 hook 逾時不再阻塞其他 hook，最壞情況從 `n × 5s` 降為 `5s`。
- **多 session 寫入保護**：`usage_statusline.py` 的 `save()` 加入 `fcntl.LOCK_EX` 檔案鎖，防止多個 Claude Code session 同時寫入時資料互蓋。
- **Python 路徑優先順序**：`setup_hook` 安裝 hook 時改用 `_find_system_python()`，優先選 `.app` 內建 Python，其次 `/usr/bin/python3`，避免 Xcode 更新後 `shutil.which("python3")` 指到壞掉的 stub。
- **FSEvents 事件驅動 UI 更新**：`menubar` 改用 CoreServices `FSEventStream`（ctypes）監聽 `~/.claude/`，`agentdeck-status.json` 一有變動立即觸發 `_refresh()`，更新延遲從最多 60 秒降至毫秒；`NSTimer` 降為 300 秒 fallback，CoreServices 不可用時自動降級。

## [0.11.1] - 2026-05-24

### 修正
- **[P0] 已發佈 .app 在 macOS Sequoia / arm64 一開就閃退**（感謝 @cmhcm 的 [#6](https://github.com/aqua5230/usage/pull/6)）：v0.10.0 / v0.10.1 / v0.11.0 三個 release 都受影響。Root cause 是 `i18n.py` 在 py2app 打包後會被壓進 `lib/python313.zip`，但 `i18n.json` 是放在 `Contents/Resources/`；舊版用 `Path(__file__).with_name("i18n.json")` 拼路徑，會變成「穿過 zip 檔的無效路徑」，第一次讀就 `NotADirectoryError` 炸掉。修正：新增 `i18n.packaged_resource_path()` helper，優先讀 py2app 啟動時注入的 `RESOURCEPATH` 環境變數（指向 `Contents/Resources/`），找不到再退回原本的 source-mode 路徑。四個讀打包資源的 call site 全部換新（`i18n.py` / `tui.py` / `main.py` / `menubar.py`），原始碼模式跑法完全不受影響。

### 變更
- **打包設定補齊**：`pyproject.toml` 的 `py-modules` 補上之前漏掉的 `burn_rate` / `update_checker` / `tips_loader` / `usage_lang` / `usage_statusline_forwarder`，`packages.find` include 補上 `panels*`；非 editable 安裝才能拿到完整程式碼。
- **`.app` License metadata 對齊**：`setup_app.py` 的 `NSHumanReadableCopyright` 從舊的 `MIT License` 更新成 `Copyright © 2025-2026 lollapalooza. Licensed under AGPL-3.0-only.`，與 `pyproject.toml` 宣告一致。
- **`pricing_cache.json` 路徑統一**：`analyzer/cost.py` 的快取路徑從專案根目錄改為 `~/.claude/pricing_cache.json`，與 `pricing.py` 同步；移除 repo 根目錄一顆 1.1 MB 的孤兒快取檔。
- **面板名稱走 i18n**：`panels/__init__.py` 九款面板的顯示名稱改用 `i18n_key`，i18n.json 五語言補齊；英 / 日 / 韓系統的「更換面板」選單不再混入中文面板名。
- **狀態檔錯誤訊息走 i18n**：`usage_client.py` 的「找不到狀態檔」和「狀態檔尚無配額」兩段提示走 `_t()`，五語言齊全。
- **analytics CLI 讀檔順序對齊主程式**：`adapters/rate_limits.py` 之前只讀 `~/.claude/tt-status.json`，現在改成 `agentdeck-status.json` → `usag-status.json` → `tt-status.json` 三路 fallback，與 `usage_client.py` 一致。
- **README 補 v0.11.0 更新檢查說明 + GitHub Releases 網路例外**：README.md / README.en.md 都加上「更新檢查」段落、把 GitHub Releases API 明列為第二個網路例外（第一個仍是 LiteLLM 價格表）。

## [0.11.0] - 2026-05-24

### 新增
- **App 內檢查更新（Stage 1）**：開 app 時自動到 GitHub Releases 查最新版（24 小時最多檢查一次，避免每次開都被打擾）；發現新版會跳出視窗顯示版本號＋ release notes，三顆按鈕「前往下載 / 稍後再說 / 跳過此版本」。「前往下載」會用預設瀏覽器打開 Release 頁，你手動下載新版蓋掉舊版即可（Stage 2 才會做 Sparkle 全自動下載＋替換）。
- **「更換面板」選單新增兩條**：
  - **自動檢查更新**（可勾選）：取消勾選後完全關閉啟動時的自動檢查，只保留手動入口。
  - **立刻檢查更新**：手動觸發一次檢查，忽略 24h cooldown 與「跳過此版本」設定；沒新版也會跳視窗告知「已是最新版本」，網路錯誤時跳「檢查更新失敗」。
- 偏好設定沿用既有 `~/.claude/agentdeck-preferences.json`，新增三個 key：`auto_update_check`（預設 true）、`update_dismissed_at`（Unix 時間戳）、`update_skipped_version`（被跳過的版本號）。

### 變更
- `setup_app.py` 把 `pyproject.toml` 與 `update_checker` 一併納入 py2app 打包——讓 .app 版在 `importlib.metadata` 抓不到版本時可 fallback 讀 `pyproject.toml`。

## [0.10.1] - 2026-05-24

### 修正
- **Weekly burn-rate 警告誤報**：對 7 天 weekly quota 套用最近 10 分鐘的燒率外推會過度激進（例：56% 已用 → 預測 5h50m 用完 → 顯示「剩 5h50m 用完(重置還要 4d6h)」），實際使用者不會 24/7 維持那速度。修正方式：`_quota_row` 新增 `warning_max_seconds` 參數，weekly 三處呼叫傳入 24h 上限——預測用完時間超過 24 小時就不再警告。session 警告行為完全不變。

## [0.10.0] - 2026-05-24

### 新增
- **HTML 報告「分享」按鈕**：報告右上角新增分享按鈕，點開後可選「另存一份 .html」或「複製檔案路徑」，把報告透過 AirDrop / Mail / Slack / 訊息傳給同事或主管；對方用瀏覽器打開即可閱讀，手機電腦皆支援。
- **下載時可隱藏專案名稱**：分享 modal 內含「隱藏專案名稱」勾選框（預設打勾，隱私優先），勾選後另存的 HTML 會把所有專案名稱替換成 `Project 1 / Project 2 / ...`，不影響當前螢幕顯示。
- **HTML 報告 sponsor 區重做**：兩個 Ko-fi 徽章夾住品牌標語 `No cloud. No tracking. Just yours.`（五語言統一不翻譯），標語帶輕微晃動動畫吸引目光；下方新增 GitHub repo 連結（github.com/aqua5230/usage）。

### 變更
- **statusLine 第二行（累計問答 / 快取 / 花費）移除**：簡化視覺，主要監控資訊集中在第一行（5h / 7d / Context window）與第三行（會話時長、模型）。
- **HTML 報告 KPI 卡片寬度調整**：tokens / cost 兩張較寬，sessions / messages / active days 三張較窄（grid 比例 1.5fr 1.4fr 1fr 1fr 1fr），避免 9 位數 token 數字換行。

### 移除
- HTML 報告底部 `usage · 本機分析 · 資料不離本機` footer 行 —— 由 sponsor 區的 GitHub 連結取代。

## [0.9.1] - 2026-05-23

### 修正
- **TUI 模式輪詢失效**：`poll_usage` 函式內 `continue` 導致每次 timeout 後直接跳回迴圈頂端，狀態永遠停在初始那次 fetch，之後不再更新。改為 `pass` 使輪詢邏輯正常執行。
- **環境變數名稱不一致**：`USAG_FORCE_GROUP`（v0.1.x 舊前綴）改為 `USAGE_FORCE_GROUP`，與專案其他環境變數統一命名。
- **每次 refresh 重複掃 filesystem**：`_refresh_in_background` 原本對 `history_loader.load_entries` 呼叫 4 次（24h × 2、168h × 1、720h × 1），現改為一次性讀取 720h 超集並向下傳遞，省去重複 I/O。

### 變更
- `pricing.py` User-Agent 從過期的 `usage/0.2` 更新為 `usage/0.9`。
- `--setup` 執行時不再多印「無需 migration」訊息（全新安裝環境下的無意義輸出）。

## [0.9.0] - 2026-05-22

### 新增
- **新增「世界盃 2026」面板**：FIFA 電視轉播 HUD 風格。鮮綠球場俯視圖（草皮條紋＋白色場線、中圈、禁區、角弧），深色廣播記分板顯示 Claude / Codex Session 大號數字（38px），雙向對戰條（Claude←中線→Codex）取代傳統單向進度條，Canvas 動畫：一顆五邊形足球在下半區滾動，兩隊各 6 個棒人球員緩慢跑位，距球最近的球員以 0.8 px/frame 追球並踢球改變方向（各隊冷卻 60 frames），底部 MATCH STATS 積分榜，用量 ≥ 85% 時觸發黃金進球彩蛋。

## [0.8.0] - 2026-05-22

### 新增
- **新增「稜鏡街機」面板**：深紫黑底，Canvas conic 彩虹光暈緩慢旋轉，幾何稜鏡碎片（三角形/菱形）隨機漂移，彩色光點粒子閃爍，卡片採全息漸層邊框（CSS background-clip 技巧），進度條全光譜 rainbow gradient + 掃光。
- **新增「黑洞視界」面板**：純黑宇宙背景，Canvas 2D 繪製星場（120 顆含閃爍星）、旋轉吸積盤（橙黃白漸層橢圓，都卜勒左亮右暗）、光子環、事件視界藍紫光暈，橙色粒子沿橢圓軌道流動，琥珀色玻璃卡片。

### 修正
- **修正三個面板底部多餘空隙**：水族箱、稜鏡街機、黑洞視界的 `.projects-card` 補上 `flex: 1`，內容現在正確撐滿面板高度。
- **三個動畫面板卡片透明度調低**：水族箱、稜鏡街機、黑洞視界卡片 background opacity 從 0.5–0.75 降至 0.14–0.28，背景動畫透出更多。

## [0.7.0] - 2026-05-22

### 新增
- **新增「午夜水族箱」面板**：第六款內建面板，深海動畫主題 —— Canvas 2D 氣泡上升（42 顆，隨機漂移）、4 隻 CSS 水母（上下浮動＋青色發光）、生物發光粒子點綴背景。玻璃感卡片搭配 backdrop-filter blur，進度條帶掃光動效。新增 i18n key `panel_aquarium`（5 語齊全）。
- **修正 .app 語言偵測**：改用 `NSLocale.preferredLanguages()` 取代 `currentLocale().localeIdentifier()`，讓 bundle 內語言不再被 `CFBundleDevelopmentRegion = English` 覆寫，繁中使用者點 .app 後正確顯示中文。

## [0.6.9] - 2026-05-22

### 新增
- **新增「雲圖觀測」面板**：第五款內建面板，氣象風視覺 —— 淡藍天空漸層、白色雲層（feGaussianBlur 柔邊）、淡藍等高線、半透明玻璃卡片。整體淺色調，搭配 backdrop-filter 讓雲透出。新增 i18n key `panel_cloud_observation`（5 語齊全）。

## [0.6.8] - 2026-05-22

### 修正
- **修正 .app 啟動時找不到 i18n.json**：py2app 打包資源清單補上 `i18n.json`，menu bar 與 Web panel 載入多語系檔案時會優先讀取 `.app` bundle 的 `Contents/Resources/i18n.json`，再 fallback 到原始碼路徑，避免 v0.6.0 以上版本啟動即發生 `FileNotFoundError`。

## [0.6.7] - 2026-05-22

### 修正
- **燃燒速度警告誤判**：v0.6.6 上線後實測發現,在 app 剛重啟、樣本還不夠的情況下,即使百分比只用了 1% / 14% / 36% 也會跳紅色警告。原因是 2 點斜率只用 2-3 個樣本太不穩,而且低百分比時剩餘緩衝大、根本沒有緊迫性。修正方式加兩道安全閥:預估只在「最近 10 分鐘內樣本 ≥ 5 個、跨度 ≥ 5 分鐘」時才生效;警告只在「當下百分比 ≥ 50%」時才替換 reset 文案。其他情況一律維持原本的「重置 X」顯示。

## [0.6.6] - 2026-05-22

### 新增
- **燃燒速度警告**：當 app 預估你照目前用法會在額度重置前先用完時，原本「重置 X 分鐘」那行會自動換成紅色警告：「⚠ 剩 X 分用完（重置還要 Y 分）」。沒事的時候面板長得跟原本一樣，完全不打擾。覆蓋 Claude Code Session / Weekly 與 Codex Session / Weekly 共 4 個額度，4 款面板（Classic / Matrix / Newspaper / Win95）各自配對應主題的紅色。內部用 15 分鐘滾動樣本 + 最近 10 分鐘斜率推估，重置時自動清掉舊樣本避免誤報。

## [0.6.5] - 2026-05-22

### 新增
- **「開機自動啟動」開關**：popover 的「更換面板」選單新增一條可勾選的「開機自動啟動」項目，勾選後 usage 會在你下次登入時自動啟動，不必每次手動開。.app 版與原始碼版會各自產生對應的 LaunchAgent 設定檔；取消勾選只移除設定檔，不會關掉正在執行的 app。

### 變更
- README「開機自動啟動」章節補上 popover 開關說明（繁中 / 英文）。

## [0.6.4] - 2026-05-22

### 新增
- **「復古報紙」面板**：第四款內建面板，重現舊報紙頭版風格 —— 米黃報紙底、明體油墨字、雙線版心框、報紙欄頭式標題、細墨線分隔、暖墨實心進度條。卡片排版與資料邏輯沿用 Classic，差異只在 CSS 樣式。

### 修正
- **繁體中文系統被誤判為簡體中文**：`_detect_language()` 原本讀 `NSLocale.languageCode`，它只回傳不帶地區的 `"zh"`，繁中系統因此被正規化成簡體。改讀保留地區資訊的 `localeIdentifier`（如 `zh_TW`），繁中系統現在正確顯示繁體中文。

### 變更
- README 面板章節更新為四款面板並列截圖（繁中 / 英文）。

## [0.6.3] - 2026-05-22

### 新增
- **「視窗 95」面板**：第三款內建面板，重現 Windows 95 經典桌面介面 —— teal 桌布、寶藍漸層標題列、灰色 3D outset 視窗、chunked 分格進度條、凸起塑膠按鈕、Tahoma 字體。
- **面板可指定專屬視窗尺寸**：`HTMLPanel` 新增 `width` / `height` 參數，每款面板能依內容量使用合身的 popover 尺寸（預設仍為 364×812）。視窗 95 內容較精簡，使用 364×768。

### 變更
- README 面板章節更新為三款面板並列截圖（繁中 / 英文）。

## [0.6.2] - 2026-05-22

### 修正
- **駭客任務面板「專案用量」資料夾圖示消失**：三張卡片 inline `style="--accent: var(--accent)"` 是自我參考的 cyclic CSS variable，依 CSS 規範會被判 invalid 並 unset，導致 inline SVG 的 `stroke="var(--accent)"` 取不到顏色變透明。Claude / Codex 卡用 `<img>` 不受影響，但 projects 卡的 SVG 資料夾圖示因此失蹤。`--accent` 已在 `:root` 定義並會 inherit，三個 cyclic inline style 是無意義的覆寫，移除後圖示正常顯示。

## [0.6.1] - 2026-05-22

### 新增
- **駭客任務（Matrix）面板**：黑底螢光綠字 + 數位雨動畫的第二款面板。卡片標題、配額條、專案排行、footer 全部沿用 Classic 排版，差異只在配色與背景。透過 popover 上的「⇄ 更換面板」按鈕切換。
- README 補上 Matrix 面板截圖（繁中 / 英文），同時對照 Classic 面板。

### 修正
- Matrix 面板標題 `line-height: 1` 在 CJK 字符（如「專案用量」「専案使用量」）下方筆畫與 `text-shadow` 光暈會被卡片邊界裁切；改為 `1.25` 後 5 種語系標題完整顯示，與 30×30 圖示維持垂直對齊。

## [0.6.0] - 2026-05-22

### 新增
- **多語言介面（i18n）**：自動偵測 macOS 系統語言，支援繁體中文、簡體中文、英文、日文、韓文。不需任何設定，系統語言是什麼就顯示什麼。
- **`AGENTDECK_LANG` 環境變數**：可強制指定語言（例如 `AGENTDECK_LANG=ja`），方便開發與測試。

### 變更
- **授權從 MIT 改為 AGPL-3.0**：修改後發佈的版本必須開源，保護原作者權益。
- **popover 底部加入 attribution 小字**：`based on usage by lollapalooza`。

### 修正
- 移除 `usage_client.py` 中硬寫的中文狀態字串（「✓ 已同步」），改由 i18n 系統統一處理。

## [0.5.0] - 2026-05-21

### 新增
- **專案用量新增「月」切換**：「今日 / 7 日 / 月」三段循環，可查看近 30 天各專案的 token 用量與費用。

### 修正
- **專案用量費用正確計算**：之前因為 Claude Code 的 JSONL 沒有寫入 `costUSD` 欄位，所有專案顯示 $0.00；現在改用與「今日費用」相同的 `calculate_cost()` 計算，數字一致。
- **備援定價 Opus 修正為 $5/M**：離線時備援的 Opus 單價從 $15/M 修正為 $5/M，與 LiteLLM 實際值一致。

### 改善
- 專案用量的 SVG 圖示尺寸調整為與 Claude Code / Codex 圖示一致（30×30）。

### 移除
- 移除 Taiwan、Matrix、ECG、Minimal、Sketch 五個 PyObjC 原生面板，統一改為 HTML/CSS 架構，新面板設計中。
- 移除 Antigravity 用量追蹤（Google OAuth 憑證不應寫入原始碼；功能待架構調整後重新設計）

## [0.4.0] - 2026-05-20

### 新增
- **預設面板改為 WKWebView + HTML/CSS render**：classic 預設面板改由共用 HTML/CSS 層繪製，為後續 Windows 版本鋪路；macOS 仍透過 `NSPopover` 內嵌 `WKWebView` 呈現。
- **Antigravity 額度追蹤**：popover 現在顯示 Claude Code / Codex / Antigravity 三張卡；Antigravity 卡含目前用量（Session）與每週上限（Weekly）兩排。
- Antigravity 桶 `remainingFraction == 1.0`（未使用）時隱藏重置時間，避免 API 滾動 placeholder 顯示成永遠的「重置 ~24h」。

### 變更
- `antigravity_loader` 依重置視窗自動分流：短窗歸為 Session，長窗歸為 Weekly；Google API 補上週 bucket 時 Weekly 會自動填值。
- WKWebView 整合加入 JS bridge（refresh / quit / switch）、預先載入與深色 layer，減少開啟時白閃；切換面板時會 teardown 以解除 retain cycle。
- 面板按鈕加入點擊壓深 + 微縮反饋。
- 新增依賴：`pyobjc-framework-WebKit`、`pyobjc-framework-Quartz`。

### 移除
- 移除 `panels/classic.py` CoreGraphics 版本，改由 `HTMLPanel` 取代。

### 內部
- `codex_loader` / `history_loader._as_int` 型別精確化為 `max(0, int(value))`。
- 改用 Quartz `CGColorCreateGenericRGB` 建立 `CGColorRef`，消除啟動時的 `ObjCPointerWarning`。

## 0.3.3 — 2026-05-19

### 新增
- **Minimal 面板**：深色簡約風格，Linear / Raycast 設計語言。近黑底色（`#0A0A0C`）、圓角卡片、accent 色進度條（Claude 暖橘 / Codex 青色）。每張卡各有 Session（大字 26pt）與 Weekly（24pt）兩列，各自含標籤、百分比數字、2px 進度條、重置倒數；頁尾卡片以左標籤（muted）+ 右數值（bright）雙欄呈現速率、狀態、今日花費，列間加分隔線。三顆按鈕（立即更新 / 結束 / 切換面板）沿用 accent 漸層 + 半透明邊框設計。

## 0.3.2 — 2026-05-19

### 新增
- **ECG 心電圖面板**：醫療監視器風格面板。`ECGView` 以 `NSTimer`（80ms）驅動雙通道 ECG 波形動畫，LEAD A 對應 Claude Code、LEAD B 對應 Codex；波形振幅隨 quota 使用率縮放，速率（burn rate）越高波形節奏越激烈。文字標籤與波形區域垂直分區，互不重疊。

## 0.3.1 — 2026-05-19

### 新增
- **駭客任務面板（MatrixPanel）**：黑底綠字的 Matrix 數位雨動畫面板。`MatrixRainView` 以 `NSTimer`（80ms）驅動，每幀在每列畫一個頭字元（全亮）＋ 10 格漸暗拖尾，字元池為片假名 + 數字。卡片區改為半透明深綠底 + 綠色邊框，所有按鈕與標題改為終端機方括號風格（`[ SWITCH ]`、`[ REFRESH ]`、`[ EXIT ]`）；rate/status/today 標籤改為大寫英文前綴。

## 0.3.0 — 2026-05-19

### 新增
- **面板切換系統**：popover 右上角新增「⇄ 更換面板」按鈕，點下去出現 NSMenu 列出所有已註冊面板；選擇後立即套用最新狀態並透過 `NSUserDefaults`（key `usage.activePanelId`）持久化，下次啟動記得上次選的面板。
- **預設面板（ClassicPanel）**：保留原有兩張卡 + 速率/狀態/今日佈局，切換按鈕嵌入 Claude 卡右上角，新增 `ClassicSwitchButton` 在 light/dark 兩種外觀下都清晰可見。
- **台灣用量監控面板（TaiwanPanel）**：紅底白字主題（純 20 行 `ThemeConfig`），頂部標題列含 TAIWAN 旗 icon、「台灣用量監控」標題、切換按鈕，整體 popover 高度 574 → 672。
- 新增 `panels/` 模組：`base.py` 提供 `Panel` Protocol、`ThemeConfig` dataclass、`ThemedPanel` 通用實作與 `NSUserDefaults` helper；`classic.py` / `taiwan.py` 為具體面板；`__init__.py` 提供 panel registry（`get_panel(id)`、`all_panels()`、找不到 id 自動 fallback 到 classic）。
- 新增 `assets/taiwan.png`，並在 `setup_app.py` 的 `resources` 清單登錄，確保 `.app` bundle 內含此資源。

### 重構
- `menubar.py` 大幅縮減（1041 → 524 行）：所有 popover 視圖繪製與排版邏輯抽到 `panels/` 模組；`PopoverViewController` 改為輕量 container，依目前選的 `Panel` 動態 rebuild view；`AppDelegate` 新增 `switchPanel:` / `selectPanel:` 與 `_set_active_panel_id` 處理面板切換流程。

### 測試
- 新增 `tests/test_panels.py`（11 個 case）覆蓋：panel registry 內容、各面板 `preferred_size`、`NSUserDefaults` round-trip、找不到 id 的 fallback、`ThemeConfig` 套用、`ThemedPanel` 有無 header 的高度差。

## 0.2.1 — 2026-05-18

### 修正
- `scripts/install-hook.sh`：產生 statusLine command 時改用 `shlex.quote()` 包裹路徑，與 `setup_hook.py` 對齊，避免使用者 Python 路徑或 hook 路徑含空白時 hook 安裝失效。
- `pricing.py`：`_pricing_cache` 改記錄 source（cache / fetched / fallback）與時間，fallback 結果改成 10 分鐘短 TTL，避免離線啟動後即使網路恢復成本估算也永久卡在舊 fallback。
- `menubar.py` / `codex_loader.py`：silent except 改成 `AGENTDECK_DEBUG=1` 時印 `logger.warning(exc_info=True)`，未設定時保持靜默；除錯時不會再看似「沒安裝 Codex」實際是解析失敗。

### 文件
- `README.md` / `README.en.md`：在價格表說明段補一句「首次啟動沒快取會同步抓一次，網路慢時可能等 ~10 秒」，避免新使用者以為當機。

### 測試
- 新增 `tests/test_main.py`（9 個）覆蓋 `parse_args` 與 `_apply_outcome` 行為。
- 新增 `tests/test_menubar.py`（14 個）覆蓋純函式：`format_human_time`、`_format_percent`、`_bar_color`、`_quota_row`、`_missing_row`、`_today_title(mock=True)`、`_empty_state`、`_error_state`、`_popover_size`。
- 新增 `tests/test_pricing.py` 4 個 case 覆蓋 fallback TTL、retry 後 fetched、fetched / cache 不重抓。
- 全測試從 63 → 90 passed。

## 0.2.0 — 2026-05-18

### 破壞性變更
- app 內部識別從 `usag` 改成 `usage`：bundle id、檔名、launchctl label、`~/.claude/` 路徑全數改名。

### 新增
- `setup_hook.py` 自動偵測並清除舊 v0.1.x `usag` 殘留：hook 腳本、settings 內 statusLine、備份 key 與 status 檔。
- `install-launchagent.sh` / `uninstall-launchagent.sh` 會自動清掉舊 LaunchAgent plist 與 label。
- `usage_client.py` 讀檔加入舊 `usag-status.json` fallback，提供升級過渡相容。

### 修正
- app 對外名稱與內部 bundle 識別統一為 `usage`。

## 0.1.11 — 2026-05-18

### 修正
- `setup_app.py` 補打包 `usag_statusline.py`，確保 `.app` 內有 hook 原始檔。
- `setup_hook.py` 在原始碼模式與 `.app` bundle 模式都能解析 hook 來源路徑。

### 介面
- popover 偵測到找不到狀態檔時新增「立即安裝 hook」一鍵救援按鈕。

## 0.1.10 — 2026-05-18

### 介面
- 進度條顏色依用量動態切換：< 50% 維持品牌色、50–80% 轉琥珀黃、≥ 80% 轉警告紅。

### 修正
- `codex_loader.py`：Codex 用量改用最後一次 token 事件時間做 `hours_back` 過濾；逐檔容錯排序，壞檔不拖垮整批讀取。
- `history_loader.py`：缺 id 時改用複合 key 去重；排除 bool 與負數 token 值。
- `usage_client.py`：`rate_limits` 子欄位非 dict 時補防衛。
- `setup_hook.py`：寫入前驗證 settings 格式；備份欄位非 dict 時安全重建。

### 文件
- README 修正三處事實錯誤：網路聲明、Codex 資料來源描述、今日成本為估算值。
- README 加入「快速開始」表格、「下載現成 App」段落、「常見問題排查」表格。

## 0.1.9 — 2026-05-18

### 介面
- 進度條顏色依用量動態切換：< 50% 維持品牌色（Claude 橘 / Codex 青）、50–80% 轉琥珀黃、≥ 80% 轉警告紅。

### 修正
- 狀態列「已同步」來源標籤從 `usag-status` 改成 `usage`，跟對外名稱一致。
- `setup_hook.py`：用 `shlex.quote()` 包 interpreter 與 hook 路徑，修復專案目錄含空格時 hook 永遠不跑的問題（PR #1，感謝 @DennisWei9898）。
- `usag_statusline.py`：把 `datetime.UTC`（Python 3.11+ 限定）改成 `timezone.utc`，相容 macOS 系統 Python 3.9（PR #1，感謝 @DennisWei9898）。
- `codex_loader.py`：Codex 用量改用最後一次 token 事件的時間做 `hours_back` 過濾，長 session 的近期 token 不再被誤排除；逐檔容錯排序，壞檔不拖垮整批讀取。
- `history_loader.py`：缺 `message_id` / `request_id` 時改用複合 key 去重，降低誤刪有效紀錄的機率；token 解析排除 bool 與負數。
- `usage_client.py`：`rate_limits` 及子欄位非 dict 時補防衛，避免 `.get()` 出錯。
- `setup_hook.py`：寫入前先驗證 `settings.json` 格式；備份 statusLine 的欄位非 dict 時安全重建。

### 文件
- README 把「打 API」「打網路 API」等大陸慣用語改成「呼叫 API」「連網路」。

## 0.1.8 — 2026-05-18

### 介面
- popover 重新設計：
  - Claude Code / Codex 卡片左上加上品牌 icon（`claude.webp` / `codex.webp`）。
  - 卡片底色與進度條改為漸層填色（`NSGradient`），accent 配色調亮（Claude 偏暖橘、Codex 偏青）。
  - 「立即更新」與「結束」按鈕改為自繪的 `ActionButton`，分主／次樣式（主按鈕走 accent 漸層、次按鈕走半透明邊框）。
  - 速率 / 狀態 / 今日花費收進獨立的第三張卡片，與上方兩張視覺一致。
  - 各 spacing、字重、字距與 muted 顏色重新校正一輪，提高深色 / 淺色模式下的對比度。

### 打包
- `setup_app.py` 把 `claude.webp` / `codex.webp` 加入 py2app `resources`，確保 `.app` bundle 帶得上 icon。
- `menubar.py` 改用 `NSBundle.mainBundle().pathForResource_ofType_` 解析 icon 路徑，dev 模式（launchagent 直接跑 `main.py`）與 `.app` bundle 兩種佈署都找得到資源檔。

## 0.1.7 — 2026-05-18

### 文件
- README 加上 5 顆 badge（CI 狀態、最新 release、Python 版本、平台、license）。
- README 「資料來源」段加上一張 mermaid 流程圖，把「Claude Code → hook → JSON 檔 → usage」這條鏈視覺化，並明確標出 `Anthropic API` 是**不會被呼叫**的（虛線斷開）。
- 新增 `CONTRIBUTING.md` / `CONTRIBUTING.en.md`（雙語）：寫清楚 issue / PR 要附什麼、merge 前必跑哪三項檢查、改 code 不能動的技術短名 / UI 常數、CHANGELOG 雙語規矩、commit message 風格。

### 測試
- 新增三個測試檔，蓋住三個高風險「I/O / parse 邊界」模組（這幾個模組原本零測試，是 0.1.2 → 0.1.3 那種「改一處漏一處」最容易爆的地方）：
  - `tests/test_usage_client.py`：`_read_status_file` 兩條路徑都不存在 / USAG_STATUS 壞 JSON / fallback；`_build_snapshot` 缺欄位 / 百分比超界 clamp；`ClaudeUsageClient` mock 跟 real mode 的 outcome。
  - `tests/test_codex_loader.py`：`load_entries` sessions dir 不存在 / valid JSONL / hours_back cutoff filter / 壞 JSON line / 缺欄位 / `_parse_timestamp` 三種 ISO 8601 變體；`load_rate_limits` 沒檔案回 None / 有檔案讀出 5h + weekly 兩段。
  - `tests/test_setup_hook.py`：`setup` 全新環境 / 已有自訂 statusLine 備份 / 重複 idempotent；`unsetup` 還原備份 / 沒裝過時的行為；`_is_usag_hook` 判斷邏輯。
- 測試全程用 `monkeypatch` 注入路徑常數，**沒碰真實 `~/.claude` 或 `~/.codex`**（有對 mtime 做 before/after 比對驗證）。
- 測試總數從 44 → 60，執行時間 0.04s → 0.08s。

## 0.1.6 — 2026-05-18

### 變更
- 對外名稱統一從 `usag` 改成 `usage`，跟 GitHub repo 名稱對齊：
  - `pyproject.toml` 的 `name` 從 `"usag"` 改成 `"usage"`（PyPI / `pip list` 看到的就是 `usage`）。
  - `README.md` / `README.en.md` 標題與 prose 都改成 `usage`。
  - `.github/ISSUE_TEMPLATE/bug_report.md` 內提到的 commit 命令也對齊。
- **不變的部分**（避免打到已安裝的使用者）：所有檔案路徑、設定 key 跟 binary 名稱仍保留 `usag` 前綴 —— `~/.claude/usag-status.json`、`~/.claude/usag-statusline.py`、`~/Library/Logs/usag/`、`com.lollapalooza.usag` (LaunchAgent label)、`usag.app` (bundle)、`USAG_DEBUG` (env var)、`settings.usag.previousStatusLine` (JSON key) 完全沒動。技術 contract 短名是 `usag`，對外名稱是 `usage`。

## 0.1.5 — 2026-05-18

### CI
- `actions/setup-python` 從 v5 升到 v6（v6 用 Node.js 24）。GitHub 之前的警告：v5 跑在 Node.js 20，2026-09-16 之後 runner 會強制升 Node 24。先升避免之後 release 流程突然壞掉。

### 文件
- `pyproject.toml` 的 `description` 從「在 macOS 終端機顯示 Claude Code 用量的繁中小工具」改成「usage — 在 macOS menu bar 顯示 Claude Code 用量的繁中小工具（也提供終端機 TUI）」。原描述只提終端機，跟現在 menu bar 主導的事實不符，也順手讓 PyPI / GitHub 上看到的專案名稱跟 repo 對齊。

## 0.1.4 — 2026-05-18

### CI
- Release workflow（`.github/workflows/release.yml`）改成 self-heal：tag 推上去之後，如果對應的 GitHub release 還沒建立，會先用 `gh release create` 補建（空 notes、target 指向 tag 對應的 ref），再上傳 `usag.app.zip`。0.1.3 發版時遇到的「workflow 假設 release 已存在所以上傳失敗」不會再發生。

### Build
- `menubar.py` 的 mypy 設定從整檔 `# mypy: ignore-errors` 收緊成 `disable-error-code="import-untyped,misc"`，只放過 PyObjC 缺 stub 跟動態基底類別這兩類錯。其餘型別錯誤現在會被 mypy 抓到（之前 `tracker.sample` AttributeError 類的事，這層本來就該擋下）。

## 0.1.3 — 2026-05-18

### 變更
- Popover 改版：Claude / Codex 兩段改用淡色內嵌卡片包起來，群組感更明確；間距、字重、footer 字色一併重整。卡片填色會跟著系統 Dark / Light 自動切換。
- `docs/popover.png` 換成新版的截圖。

### 修正
- Popover 不再顯示「狀態：錯誤 (AttributeError)」、Claude 兩條 quota 不再卡在 `--`。`menubar.py` 還有一行 `self.tracker.sample(...)` 是 0.1.2 移除 `UsageRateTracker.sample()` 時漏掉的呼叫站，每次成功刷新都會丟 `AttributeError`、被外層 try/except 吞成錯誤狀態；這次拿掉了。`tracker.group()` 本來就會自己讀歷史 entries，不需要被餵 sample。

## 0.1.2 — 2026-05-17

### 變更
- `pricing.py`：pricing cache 從套件目錄搬到 `~/.claude/pricing_cache.json`，讓唯讀的 `.app` bundle 也能刷新快取。
- 全專案套用 `ruff format`（純格式化，沒動邏輯）。

### 移除
- `UsageRateTracker.sample()` 死碼（原本是空操作，從 `main._apply_outcome` 被呼叫）。

### Build
- `.gitignore` 新增排除 `*.egg-info/` 跟 `.pytest_cache/`。

## 0.1.1 — 2026-05-17

### 新增
- py2app `.app` bundle 打包設定（`setup_app.py`、`build_app.sh`），使用者不用開終端機就能跑 usag。
- GitHub Actions release workflow（`release.yml`）自動 build `usag.app.zip`，每次 tag release 都會自動掛上去。
- 英文版 README（`README.en.md`），兩份 README 頂部都加了語言切換。

## 0.1.0 — 2026-05-17

GitHub 首次公開 release。

### 新增
- `tests/` 底下的 pytest 測試套件，涵蓋 `pricing`、`history_loader`、`usage_rate`（44 個測試、89% 行覆蓋率）。
- CI 跑完 ruff 跟 mypy 之後會再跑 `pytest -v`。
- GitHub Actions CI 會在 push 到 main 或開 PR 時跑 `ruff check` 跟 `mypy`（macos-latest runner、uv 管依賴）。
- `USAG_DEBUG=1` 環境變數可開 warning level log，原本靜默的 OSError 站點會吐訊息。
- `.github/` 底下放了 issue templates（bug report、feature request）跟 PR template。

### 變更
- `menubar.py`：I/O 從 AppKit 主執行緒搬到背景（`threading.Thread` + `performSelectorOnMainThread_withObject_waitUntilDone_`），消掉每次刷新時 UI 會凍一下的問題。`_refresh_in_flight` flag 防止重入。
- `usage_rate.py`：`group()` 加 30 秒 TTL 快取；不會每次 TUI tick 都重掃過去一小時的 JSONL。
- `menubar.py`：provider 區塊之間的分隔線重新置中（first_y=178、second_y=352）。「今日」狀態列字級回到 12pt，跟 footer 其他行一致。
- README：改用 `python3` 而不是 `python`（uv venv 只裝了 `python3` symlink）；補了 `USAG_DEBUG` 的說明。

### 修正
- `setup_hook.py` 跟 `pricing.py` 改用 atomic write（`tempfile.mkstemp` + `os.replace`）；寫到一半 crash 不會再弄壞 `~/.claude/settings.json` 或 `pricing_cache.json`。
- `install-launchagent.sh` 改用 `BASH_SOURCE` 算出專案目錄；之前從非專案根目錄執行會壞掉。
- `uninstall-launchagent.sh` 改成清 `~/Library/Logs/usag/` 底下的 log（實際位置），不是專案目錄。
- `pricing_cache.json` 用 mtime 7 天過期，避免模型降價後還在用舊價。
- `pricing.py`、`codex_loader.py`、`history_loader.py` 裡 7 個原本靜默的 `except OSError` 站點，現在會先 log warning 再吞錯。

### 移除
- `blocks.py` — 未使用的死碼。
