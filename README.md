# Jane Street Agent Skills（繁中維護 Fork）

**繁體中文** · [English (Upstream README)](README.en.md)

> 本 repo fork 自 [`janestreet/agent_skills`](https://github.com/janestreet/agent_skills)（MIT License，預設分支 **`master`**），保留上游 `socratic-tutor/SKILL.md` 與 Git 歷史。維護差異見 [`FORK.md`](FORK.md) 與 [`docs/DIVERGENCE.md`](docs/DIVERGENCE.md)。

## 內容

目前收錄 `socratic-tutor` 技能（以蘇格拉底提問法進行診斷、0–5 級技能地圖、逐題互動、間隔複習與終評）。

本 fork 補齊 Windows 維護檢查、連結檢查、CodeQL、Dependabot 與上游 commit／PR／issue 三水位追蹤。

## 驗證

```powershell
pwsh -NoProfile -File tools/dev_check.ps1
python tools/check_upstream_updates.py --strict
```

安全掃描紀錄見 [`REVIEW.md`](REVIEW.md)。完整上游說明請見 [`README.en.md`](README.en.md)。
