# Upstream Sync

- 上游：`https://github.com/janestreet/agent_skills.git`（`master`）
- 基準水位：見 [`tools/upstream_baseline.json`](../tools/upstream_baseline.json)

同步步驟：

1. 執行 `python tools/check_upstream_updates.py --strict` 確認新增 commit／PR／issue。
2. 逐筆審查差異後以 `git merge` 同步。
3. 重跑 `verify_agent_skill_pack_safety.py` 與 `pwsh -NoProfile -File tools/dev_check.ps1`。
4. 更新 `docs/DECISIONS.md` 與 `tools/upstream_baseline.json`。
