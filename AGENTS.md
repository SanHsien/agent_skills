# AGENTS.md

本 repo 是 `janestreet/agent_skills` 的維護 fork（`SanHsien/agent_skills`，預設分支 **`master`**）。專案指令檔只放本檔，不建 `CLAUDE.md`、`GEMINI.md`。

## 鐵律

1. **預設分支為 `master`**：所有 workflow、`upstream_baseline.json` 與 Git 操作均使用 `master`。
2. **只推 `SanHsien/agent_skills`**：不對上游 `janestreet/agent_skills` 推送或開 PR（上游亦明示不接受改寫既有技能文字之 PR）。
3. **不修改上游 `socratic-tutor/SKILL.md` 與 `LICENSE.md`**：減少同步衝突。
4. **改動後驗證**：執行 `pwsh -NoProfile -File tools/dev_check.ps1` 與 `python tools/check_upstream_updates.py --strict`。
