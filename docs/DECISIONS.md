# Decisions

## 2026-12-29：建立維護 Fork（保留預設分支 `master`）

- 維持上游預設分支名稱 `master`，減少設定與同步差異。
- `verify_agent_skill_pack_safety.py` 掃描通過（FAIL `0`）；純文件技能庫無第三方套件宣告，於 `dependabot.yml` 加註 freshness waiver。
