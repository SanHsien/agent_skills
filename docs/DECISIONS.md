# Decisions

## 2026-12-29：建立維護 Fork（保留預設分支 `master`）

- 維持上游預設分支名稱 `master`，減少設定與同步差異。
- `verify_agent_skill_pack_safety.py` 掃描通過（FAIL `0`）；純文件技能庫無第三方套件宣告，於 `dependabot.yml` 加註 freshness waiver。

## 2026-12-30：減少不必要的 Actions 執行

維護者有 fork 因為推送時執行太多流程而被 GitHub 停用 Actions。本 fork 改為：只改維護紀錄的推送不跑 CI，只改文件的推送不跑 CodeQL。PR、排程與手動執行不變，所以必過檢查不受影響。維護紀錄的連結由推送前的本機檢查把關。

**重審條件**：文件類修改弄壞檢查卻沒被發現時。
