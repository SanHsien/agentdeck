# 獨立小程式／Standalone scripts

這四個檔不需要 agentdeck 主程式，只用 Python 標準函式庫。封存本 repo 前從 `usage_*.py` 複製過來，唯一的改動是改讀**同一個資料夾**裡的選用設定檔。授權同本 repo：AGPL-3.0-only，衍生自 [`aqua5230/usage`](https://github.com/aqua5230/usage)。

These four files do not need the agentdeck app and use only the Python standard library. They were copied from `usage_*.py` before this repository was archived. The only change is that optional settings files are read from the **same folder**. License: AGPL-3.0-only, derived from [`aqua5230/usage`](https://github.com/aqua5230/usage).

| 檔案／File | 用途／Purpose | Claude Code `settings.json` |
| --- | --- | --- |
| `agentdeck-terse-mode.py` | 新對話開始時要求精簡回覆／asks for brief replies when a session starts | `SessionStart`, matcher `startup\|clear` |
| `agentdeck-terse-reminder.py` | 每次送出訊息時提醒保持精簡／repeats the reminder on every message | `UserPromptSubmit` |
| `agentdeck-session-resume.py` | 新對話接續上次進度／hands over where the previous session stopped | `SessionStart`, matcher `startup\|clear` |
| `agentdeck-statusline.py` | 狀態列與額度紀錄／status line; records quota in `~/.claude/agentdeck-status.json` | `statusLine` |

安裝：複製到 `~/.claude/hooks/agentdeck/`，再把對應的指令加進 `~/.claude/settings.json`。移除時**先改設定、再刪檔案**；順序相反時，Claude Code 可能會擋下訊息。

To install, copy the files to `~/.claude/hooks/agentdeck/` and add the matching commands to `~/.claude/settings.json`. To remove them, **change the settings first and delete the files second**; otherwise Claude Code may block messages.
