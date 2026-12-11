# 更新日志

版本号按语义化版本；只记对外可见的规则、块、脚本与示例变化，不记措辞微调。

## [1.5.0] - 2026-12-11

### 新增

- 十个附加块，均来自 30 个高星仓库（2.5 万–36 万 star）的板块频次统计：`why`（为什么选它）、`live-demo`（在线试用 / 录屏）、`benchmark`（性能与复现）、`security`（披露 / 数据 / 签名）、`ecosystem`（集成与生态）、`community`（支持渠道与响应预期）、`roadmap`（路线图与 issue 政策）、`anti-features`（明确不做）、`sponsors`（赞助与商业版差异）、`citation`（BibTeX）。
- 新增 `early` 槽位：选型与演示类块排在 `what` 之后、类型块之前，读者先判断要不要继续读。
- `references/external-cases.md` 新增「30 个高星仓库的板块频次」：按应用平台 / CLI / 合集分组列样本，附频次表与取舍理由（含哪些没立块）。
- `references/block-system.md` 新增「附加块清单」：14 个块的槽位、触发条件、只写什么，以及 `why` 与 `cli-pain` / `app-value` 的重叠处理。
- `references/project-types.md` 四类各补「推荐附加块」。

### 变更

- 应用系统类成品示例补 `为什么选它`、`安全与数据`、`支持与交流` 三节（中英双版），示范新块的写法与长度。
- 块总数 33 → 43：6 公共 + 22 类型 + 14 附加 + 1 条件。

## [1.4.0] - 2026-12-11

### 新增

- `examples/app-readme-example.md` 与英文版：应用系统类成品 README，含架构图、分步启动（每步带验证命令）、角色权限表、部署与边界。
- `examples/docs-readme-example.md` 与英文版：文档合集类成品 README，含分类索引、条目卡片、最小示例、贡献规则。
  至此四类项目各有一份中英双语成品，可直接对照长度与表格列数。
- `assets/app-architecture.svg`：系统架构示意图（前端 / API / 数据库 / 后台任务 + 启动顺序带）。
- `assets/docs-structure.svg`：合集两层结构图（分类索引表 + 条目卡片）。
- `references/checklist.md`：交付前六组自查清单，⚙ 标记项由脚本自动查。

### 增强

- `check_readme.py` 新增风格检查：一级标题必须唯一、徽章不超过 5 个、配图不超过 6 张、代码块必须标语言、表格表头与分隔行列数一致；`--readme` 一次全查。

## [1.3.2] - 2026-12-11

### 新增

- `examples/skill-readme-example.md` 与英文版：技能包类型成品 README（三条安装路径、触发语、兼容表、边界）。
- `assets/skill-anatomy.svg`：技能包结构图（SKILL.md / references / assets / scripts 各管什么）。
- `CONTRIBUTING.md`：改块三步、提交前自检、不接受的改动。
- `.githooks/pre-push` 可选本地钩子 + `.gitattributes`（统一 LF）、`.gitignore`。

### 修复

- `check_readme.py` 把代码围栏里的 `## 标题` 当成真标题，导致示例里贴 Markdown 输出会误报「二级标题没进目录」；改为只统计围栏外的标题。

## [1.3.1] - 2026-12-11

### 新增

- `examples/cli-readme-example.md` 与英文版：CLI 类**填好的成品**示例（不是骨架），按自身规范写完并通过 `check_readme.py`。
- `references/project-types.md` 增加「同一个问题，四类怎么写」对照表：定位、安装、证明、配置、排错、边界六行，四类各一列。
- 本更新日志。

### 变更

- README「样例片段」改为先指成品示例、再指 About 片段；文件结构同步。

## [1.3.0] - 2026-12-11

### 新增

- `check_readme.py --peer`：比对中英两版的标题层级、图数、表数是否平行。
- `check_readme.py --blocks`：块库六类校验（登记与文件双向、双语段、占位符配对、块头 id、可关块越界）。
- `check_readme.py --all`：一条命令跑完 README、双版平行、块库。
- README 检查扩展：断图、`#readme-top` 锚点缺失、代码围栏未闭合、目录锚点错位或漏节。

### 修复

- 块头 id 校验原先用子串匹配，`cli-installx` 会被当成 `cli-install` 放过；改为正则提取后精确比对。
- `README-template.md` 排错节改为三列表，Star 记录节补上触发阈值。

## [1.2.1] - 2026-12-11

### 新增

- 可关块机制：manifest 登记 `optional`，装配脚本新增 `--skip`，`--list` 标出可关块。

### 变更

- `cli-troubleshoot` 由必选改为可关（默认装配）。

## [1.2.0] - 2026-12-11

### 新增

- CLI 类型块 `cli-troubleshoot`：症状 → 原因 → 处置三列表 + 折叠排查顺序。
- 插画上限从 2–4 张放宽到 2–6 张，补配额逻辑与排序规则。
- `assets/block-choice.svg`（选块决策图）、`assets/blueprint-layers.svg`（章节三层渐进披露）。

## [1.1.0] - 2026-12-11

### 新增

- 块化装配体系：`blocks/manifest.json` + 32 个块（公共 / 类型 / 附加 / 条件），中英双语段同文件。
- `scripts/assemble_readme.py`：按类型、语言、附加块拼骨架，自动生成目录与锚点。
- `assets/illustration-rules.md`、`assets/pipeline.svg`、`assets/block-stack.svg`、`references/block-system.md`。
- Star 记录改为条件块，写明触发阈值。

## [1.0.0] - 2026-12-11

### 新增

- 首个版本：`SKILL.md`、四类项目分型、README 章节蓝图、About 与 topics 规范、风格基线、双版 README、`check_readme.py`。
