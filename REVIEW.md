# REVIEW.md

## 2026-12-29 初次 Fork 安全與授權覆核

- **基準版本**：`janestreet/agent_skills` `master` `45a7e47ad18b692e0df94df5619bc38b482f3d51`（PR 36、issue 33）
- **授權**：`MIT`（見 [`LICENSE.md`](LICENSE.md)）
- **靜態安檢**：執行 `verify_agent_skill_pack_safety.py --pack C:\GitHub\agent_skills`（掃描 21 個檔案、未掃描 0 個）：
  - `[PASS]` FAIL `0` 項
  - `REVIEW [DYNAMIC-EXEC] .git/hooks/pre-receive.sample (line 14)` — Git 預設範例 hook（未啟用）。
  - `socratic-tutor/SKILL.md` 為純 Markdown 教學提示詞，0 FAIL、0 REVIEW。

## 2026-12-30 深度程式碼、安全與維護審查

### 已發現並修復項目

- **[Low] 維護工具邊界、lint 與 `master` 分支契約覆蓋不足**（`tools/check_links.py`、`tools/check_divergence.py`、`.gitignore`、`tests_fork/test_fork_tools.py`）
  - `check_links.py` 未忽略 fenced code block 內的範例連結、圖片語法會同時命中 `LINK_PATTERN` 與 `IMAGE_PATTERN` 導致重複計數，且 docstring 誤植 `skills/`。
  - `check_divergence.py` 有 5 項 `ruff` 告警（`PLW1510`、`FURB188` ×2、`ISC004`、`FURB105`）。
  - `.gitignore` 漏列 `.ruff_cache/`。
  - `tests_fork/test_fork_tools.py` 未強制檢查 `socratic-tutor/SKILL.md` 的 YAML frontmatter 閉合與欄位，也未驗證 workflow 皆針對預設分支 `master`。
  - 修法：補上 `_FENCED_CODE_RE` 與負向回顧 `(?<!\!)`、修正 docstring、清零上述 5 項 `ruff` 告警、`.gitignore` 補 `.ruff_cache/`（已同步 `docs/DIVERGENCE.md`），並新增 frontmatter、`master` 分支與連結回歸測試。
  - 狀態：**Fixed in `e8ac3ea` (`2026-12-30`)**

### 上游既有風險與維持原狀之設計邊界

- **上游檔案保留**：`.ocamlformat` 與 `CONTRIBUTING.md`（指向 `[README](README.md)`，維護連結檢查通過）均保持上游原貌，未新增非必要分岔。
- **預設分支一致性**：已透過契約測試鎖定 `ci.yml`、`codeql.yml`、`upstream-check.yml` 均對準 `master` 分支，避免誤寫為 `main`。
- **既有工具 `ruff` 提醒**：`tools/check_upstream_updates.py` 仍有非本次範圍之風格告警（`FURB162`、`RUF007`、`BLE001` 等），未影響執行。

### 驗證紀錄（`2026-12-30`）

- `pwsh -NoProfile -File tools/dev_check.ps1`：`check_links.py` `16` 份維護文件 `0` 缺檔、`check_divergence.py` `3/3` 相符、`tests_fork` `7` 項全過。
- `python -m ruff check tools/check_links.py tools/check_divergence.py tests_fork/test_fork_tools.py`：`All checks passed!`
- `cp1252` 模擬（`PYTHONIOENCODING=cp1252`、`PYTHONUTF8=0`）：`check_links.py` 與 `check_divergence.py` 均 exit `0`。
- 遠端告警狀態：Dependabot open alerts `0`、Code Scanning open alerts `0`。
