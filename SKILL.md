---
name: oss-readme-writer
description: 为要开源到 GitHub 的项目撰写 README 与 About 栏（仓库描述、主题标签）。当用户准备发布或开源一个仓库、需要写 README.md、仓库简介、topics 标签，或要求优化现有开源仓库的门面文案时使用。先按项目类型（Agent 技能包 / CLI 工具 / 应用系统 / 文档合集）分流写法，再用 blocks/ 块库拼装骨架（公共块 + 类型块 + 可关块 + 条件附加块），按作者专属风格基线填充：中英双语、量化卖点前置、痛点先行、特性表格化、排错症状表、图示优先、去 AI 味黑话，保证不同项目读起来风格一致、一眼可辨。不用于写项目内部文档、博客正文或代码注释。
---

# 开源 README 与 About 撰写

## 这个技能做什么

把一个待开源项目整理成对外门面：一份风格统一的 `README.md`，加一段一眼看懂的 About 仓库描述和一组主题标签。产出要让新访客快速判断「这是什么、解决什么、怎么上手」，同时所有项目读起来是同一个作者的手笔。

做法是**块化装配**：公共块管头尾骨架，类型块管四类项目的正文差异，附加块按条件加，条件块达标才装。骨架由脚本拼出来，内容由 Agent 按项目实际填充。

## 工作流程

1. **盘点项目素材**：从代码库、用户口述、已有文档里提取——定位、核心特性、技术栈与语言、安装运行方式、可演示的产出、已知边界。素材不足时只问最关键的一两点，不连环追问。
2. **判项目类型**：对照 `references/project-types.md` 归入 Agent 技能包 / CLI 工具 / 应用系统 / 文档合集；跨类型按主产物归类。
3. **选块装配**：跑 `python scripts/assemble_readme.py --type <类型> --lang zh|en` 拼出骨架；仓库满足条件时加 `--addons ci,faq,changelog,contributing`，Star 记录达标才加 `--star-record`，可关块（如 CLI 排错）确实不需要时加 `--skip <块 id>`。规则见 `references/block-system.md`。
4. **先定 About**：按 `references/about-and-topics.md` 写双语描述与标签；README 顶部的一句话标语与它保持一致。
5. **填充成稿**：逐块替换 `{{占位符}}`，按 `references/readme-blueprint.md` 决定每节详略，按 `assets/illustration-rules.md` 配 2–6 张图（常规 3–4 张）；成品里不留块标记和写法注释。
6. **自检交付**：在仓库根目录跑 `python scripts/check_readme.py --all .`，一次查残留占位符与块标记、断图、失效锚点、围栏未闭合、目录错位、图数与徽章数越界、表格列数不一致、中英两版不平行、块库不一致；再补 `--about` 与 `--topics` 查描述和标签，最后照 `references/checklist.md` 把人工项过一遍；需要作者补真实数字、链接、截图的位置明确标注，不编造。

## 风格基线（必须遵守）

- **中英双语**：中文在前讲清功能与卖点，英文在后同义复述，不逐字翻译；两版结构平行。
- **量化卖点前置**：技能数、规则条数、模式数、语言数、是否零依赖等具体数字，优先于形容词。
- **痛点先行**：先讲使用者遇到什么问题，再讲本项目怎么解决；不用泛泛的行业背景开头。
- **特性用表格**：可扫描的两列表（特性 | 说明），不用长段 bullet 堆砌。
- **去 AI 味**：删掉空话黑话，每句承载信息；具体优于抽象；不编造指标与名称。
- **诚实标注边界**：哪些已核对、哪些端到端未验证、哪些场景不适用，写清楚。
- **视觉元素齐全**：头部插画、信任徽章、分类标签、多语言切换、状态图标、目录导航与折叠块按规范落位；结构类信息优先画成 SVG，全篇 2–6 张图，常规 3–4 张。

## 资源索引

- `references/block-system.md` — 块体系与装配规则：四类块、装配顺序、块文件格式、脚本用法、改块规矩。
- `blocks/manifest.json` — 块清单：每个块的归属、位置、触发条件；改装配行为只改这个文件。
- `scripts/assemble_readme.py` — 装配脚本：按类型、语言、附加块拼骨架，自动生成目录。
- `references/personal-style.md` — 作者专属风格基线：About 范式、README 骨架、口吻纪律、视觉与交互元素、topics 惯例。
- `references/project-types.md` — 按项目类型分型：四类各自的章节侧重、用哪些块、典型误区与参照标杆。
- `references/readme-blueprint.md` — README 逐章节蓝图：每节写什么、怎么写、通行做法与取舍；含 Star 记录触发阈值。
- `references/about-and-topics.md` — About 描述公式、正反例与标签选择规则。
- `references/external-cases.md` — 按四类项目分组的标杆案例：技能包 / CLI / 应用系统 / 合集，各自写法参照、外链与致谢。
- `assets/illustration-rules.md` — 插画与图示规范：配几张图、SVG 手写规范、截图纪律、禁止清单。
- `assets/README-template.md` — 单文件兜底骨架，不跑脚本时直接套用。
- `examples/cli-readme-example.md`、`examples/skill-readme-example.md` — CLI 与技能包两类成品 README（各带英文版），示范每节写多长、表格几列，本身通过自检。
- `references/checklist.md` — 交付前清单：六组可打勾条目，⚙ 标记的由脚本自动查，其余人工过一遍。
- `scripts/check_readme.py` — 交付前自检：README 完整性（占位符、断图、锚点、围栏、目录、图数、徽章数、表格列数）、中英平行、块库一致性、About 与 topics。

## 不适用

- 项目内部设计文档、API 文档、博客正文、代码注释。
- 需要虚构截图、演示数据或用户证言的场景——占位处明确标注待补，不替作者编。
