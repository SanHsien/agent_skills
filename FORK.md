# Fork 維護說明

本 repo fork 自 [`janestreet/agent_skills`](https://github.com/janestreet/agent_skills)（預設分支 `master`），沿用 MIT License（[`LICENSE.md`](LICENSE.md)）與完整 Git 歷史。

## 為什麼維護 fork

- 追蹤 `socratic-tutor` 等 Jane Street 開源技能上游更新，搭配教學與教材工作流。
- 補齊安全掃描留痕、Windows 維護 gate 與三水位追蹤。

## 與上游的差異

| 項目 | 類型 | 說明 |
| --- | --- | --- |
| `README.md` / `README.en.md` | 調整／移動 | 上游英文 README 改名 `README.en.md`，新增繁中入口 `README.md` |
| `.gitignore` | 微調 | 附加維護工具與報告檔忽略規則 |
| `AGENTS.md`、`FORK.md`、`NOTICE.md`、`ROADMAP.md`、`SECURITY.md`、`REVIEW.md`、`CODE_OF_CONDUCT.md`、`.gitattributes`、`.editorconfig`、`pyproject.toml`、`docs/`、`tools/`、`tests_fork/`、`.cursor/`、`.github/`（含 `ISSUE_TEMPLATE/config.yml` 與 `pull_request_template.md`） | 新增 | 艦隊標準維護骨架、分岔登記檢查與 Windows CI |

上游原有的 `socratic-tutor/SKILL.md`、`CONTRIBUTING.md`、`LICENSE.md` 與 `.ocamlformat` 保持不變。
