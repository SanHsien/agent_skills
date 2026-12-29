# 路線圖

> 本 repo 後續工作的單一真相源。做完一項，就在同一個 commit 刪掉那一列；新工作只加在這裡。

## 現況

`2026-12-29` fork 自 `janestreet/agent_skills`（`master` `45a7e47ad18b`，PR 36，issue 33），安全掃描通過（FAIL `0`），完成維護骨架與三水位追蹤。

## 近期：可以直接動手

| 項目 | 為什麼 | 驗收方式 | 建議執行者 | 證據 |
| --- | --- | --- | --- | --- |

## 中期：等條件成立再做

| 項目 | 觸發條件 | 驗收方式 | 建議執行者 | 證據 |
| --- | --- | --- | --- | --- |
| 審查上游新增 commit／PR／issue | `Upstream check` 轉紅 | 更新 `docs/DECISIONS.md`、`docs/UPSTREAM.md` 與 `tools/upstream_baseline.json`；重跑 `verify_agent_skill_pack_safety.py` | 維護者 | `.github/workflows/upstream-check.yml` |

## 刻意不做

| 不做什麼 | 理由 | 什麼情況下重新考慮 |
| --- | --- | --- |
| 向 `janestreet/agent_skills` 提交修改既有技能文字的 PR | 上游 `CONTRIBUTING.md` 明言不收新技能或修改既有文字之 PR | 上游政策變更 |

## 維護方式

自有 fork，直推 `master`。改動後跑 `pwsh -NoProfile -File tools/dev_check.ps1`。
