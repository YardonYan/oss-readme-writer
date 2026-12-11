<div align="center">

<a id="readme-top"></a>

<img src="./assets/hero.svg" alt="oss-readme-writer 封面" width="100%" />

# oss-readme-writer

> 为要开源到 GitHub 的项目写 README、About 描述和 topics 标签，让不同仓库的门面读起来是同一个作者的手笔。

[![License: MIT](https://img.shields.io/badge/License-MIT-c96442.svg)](LICENSE)
[![Version](https://img.shields.io/badge/Version-1.5.0-c96442.svg)]()
![Markdown](https://img.shields.io/badge/format-markdown-6b6964.svg)
[![Zero runtime deps](https://img.shields.io/badge/deps-zero-6b6964.svg)]()

**中文** · [English](README.en.md)

</div>

## 目录

- [这是什么](#这是什么)
- [按项目类型分流](#按项目类型分流)
- [块化装配](#块化装配)
- [核心能力](#核心能力)
- [安装与使用](#安装与使用)
- [样例片段](#样例片段)
- [文件结构](#文件结构)
- [交付前自检](#交付前自检)
- [致谢与参考](#致谢与参考)
- [许可证](#许可证)

## 这是什么

写开源仓库门面时常见的几个卡点：

- **风格不一致**：几个 README 各写各的，句式、徽章、标题口径来回跳。
- **形容词堆砌**：通篇「强大、现代、赋能」，读完不知道解决了什么问题。
- **门面割裂**：README 的卖点和 About 简介、topics 标签对不上。
- **一套模板套所有项目**：技能包、CLI、管理系统、合集仓库，读者想看的东西并不一样。

oss-readme-writer 是一套 Markdown 规范加一个块库，给 AI Agent 写开源门面时套用：先判项目类型，再按类型拼块出骨架，定 About，填充成稿，最后跑自检。它本身不含可运行程序，是规则、43 个可拼装块、范例和两个零依赖脚本。

**流程**

1. **盘点素材** — 定位、特性、技术栈、运行方式、已知边界。
2. **判类型** — 归入技能包 / CLI / 应用系统 / 文档合集，确定章节侧重。
3. **选块装配** — 公共块 + 类型块 + 条件附加块，脚本拼出中英两版骨架。
4. **先写 About** — 出双语描述和 topics，README 标语与之对齐。
5. **填充成稿** — 逐块替换占位符，补图示与表格。
6. **自检交付** — 过口吻与视觉清单，标注待补项，不编造。

## 按项目类型分流

不同类型的仓库，读者和 README 重心不一样。动笔前先归类，再决定哪些章节详写、哪些折叠。

<p align="center">
<img src="./assets/type-map.svg" alt="四类项目 README 分型示意图" width="100%" />
</p>

| 类型 | 读者最关心 | README 重心 |
| --- | --- | --- |
| Agent 技能包 | 能不能装进常用 Agent、何时触发、产出什么、边界 | 触发场景 → 内含规则 → 三条安装路径 → 兼容工具 |
| CLI 工具 | 能不能一条命令跑通、常用怎么用、报错怎么办 | 痛点 → 安装 → Quick Start（命令 + 输出）→ 用法 → 配置 → 排错 |
| 应用 / 管理系统 | 怎么跑起来、技术栈架构、账号权限、如何部署 | 价值 → 架构依赖 → 分步启动 → 截图 → 部署配置 |
| 文档 / 合集 | 有哪些条目、各自做什么、怎么取用 | 分类索引 → 条目卡片 → 最小示例 → 贡献规则 |

分型细则、各类必备章节和典型误区，见 `references/project-types.md`。

## 块化装配

一份模板套所有项目会写偏。所以 README 被拆成块：公共块管头尾骨架，类型块管四类项目的正文差异，附加块按条件加，条件块达标才装。

**先判类型，再取块**

<p align="center">
<img src="./assets/block-choice.svg" alt="选块决策图：四类项目各取一组类型块，附加块与条件块按需叠加" width="100%" />
</p>

**装配流程**

<p align="center">
<img src="./assets/pipeline.svg" alt="块化装配流程：盘点素材、判类型、选块、填充内容、自检交付" width="100%" />
</p>

**四类块怎么拼成一份 README**

<p align="center">
<img src="./assets/block-stack.svg" alt="块库拼装示意：公共块、类型块、附加块组合成一份 README" width="100%" />
</p>

| 类别 | 数量 | 作用 | 例子 |
| --- | --- | --- | --- |
| 公共块 | 6 | 每个仓库都要的头尾骨架 | `header` `toc` `what` `acknowledgements` `license` `footer` |
| 类型块 | 5–6 / 类 | 四类项目各自的正文骨架，共 22 个，CLI 排错块可关 | `skill-install` `cli-quickstart` `cli-troubleshoot` `app-start` `docs-index` |
| 附加块 | 14 | 仓库满足条件才加，槽位分 head / early / body / tail | `why` `live-demo` `benchmark` `security` `ecosystem` `community` `roadmap` `anti-features` `sponsors` `citation` `ci` `faq` `changelog` `contributing` |
| 条件块 | 1 | 达标才装 | `star-record` |

**一条命令拼骨架**

```bash
python scripts/assemble_readme.py --list
python scripts/assemble_readme.py --type skill
python scripts/assemble_readme.py --type cli --lang en --addons ci,benchmark,community
python scripts/assemble_readme.py --type app --star-record --out README.skeleton.md
python scripts/assemble_readme.py --type cli --skip cli-troubleshoot
```

目录按已拼装块的二级标题自动生成，锚点按 GitHub 规则推算；被跳过或未装配的块会在标准错误里说明原因。

**条件块示例：Star 记录**

Star 趋势图不是想挂就挂，满足任一条件才装：star >= 100；仓库公开满 3 个月且仍在增长；合集 / 索引类可放宽到 50。不达标就整块省略——0 star 挂一条空曲线比不挂更难看。本仓刚建、star 为 0，所以这份 README 里没有这一块。

块清单与装配顺序见 `blocks/manifest.json`，装配规则见 `references/block-system.md`。

## 核心能力

| 能力 | 说明 |
| --- | --- |
| 块库 | 43 个可拼装块：6 公共 + 22 类型 + 14 附加 + 1 条件，中英两版写在同一文件里保持平行 |
| 附加块判据 | 14 个附加块按 30 个高星仓库的出现频次取舍，频次表与「哪些没立块」的判断写在参考案例里 |
| 装配脚本 | 按类型、语言、附加块拼出骨架，自动生成目录，可关块用 --skip 关，零依赖 |
| README 蓝图 | 14 节组织顺序，每节写什么、怎么取舍；含 Star 记录触发阈值 |
| About 公式 | 中文定位 + 量化卖点 + 边界，英文同义复述；附正反例 |
| topics 规则 | 类型 / 兼容工具 / 主题 / 形态四类，kebab-case，附禁用泛词 |
| 风格基线 | 口吻纪律、去 AI 味黑话表、配色字体令牌、徽章与折叠规范 |
| 分型分流 | 四类项目各自的章节侧重、用哪些块、典型误区与参照标杆 |
| 插画规范 | 2–6 张图的上限逻辑、排序规则、SVG 手写规范、截图纪律、禁止清单 |
| 范例片段 | 四类项目各一份成品 README（中英双语）+ 四类 About 样例 |
| 交付清单 | 六组可打勾自查项，⚙ 标记的由脚本自动查，其余人工过 |
| 自检脚本 | 零依赖 Python 脚本，拦断图、失效锚点、目录错位、图数与徽章数越界、中英不平行、块库不一致、About 与 topics 违规 |

**章节按三层排，不按作者想到的顺序排**

<p align="center">
<img src="./assets/blueprint-layers.svg" alt="章节蓝图分层：30 秒判断、3 分钟验证、要用时查细节" width="100%" />
</p>

## 安装与使用

### 作为 Agent 技能挂载

把整个目录复制到所用 Agent 的技能目录，或挂为软链；harness 按其机制发现 `SKILL.md`。

```bash
cp -R oss-readme-writer /path/to/your/skills/
```

### 手动查阅

不挂载也可以直接读 `references/` 下的规范，照着写自己的仓库门面。

**支持情况**

| 环境 / 形态 | 支持 | 说明 |
| --- | --- | --- |
| Agent 技能加载 | ✅ | harness 读取 `SKILL.md` 与引用文件 |
| 纯 Markdown 阅读 | ✅ | 无运行时依赖，任意编辑器可看 |
| 装配脚本 | ✅ | Python 3.10+，标准库实现，按类型拼骨架 |
| 自检脚本 | ✅ | Python 3.10+，标准库实现 |
| 可执行产品 / CLI | ❌ | 本技能不提供可运行程序 |

**不适用场景**

| 场景 | 为什么不适用 |
| --- | --- |
| 项目内部设计文档、API 文档 | 只面向对外门面 |
| 博客正文、代码注释 | 不在 README / About 范围内 |
| 虚构截图、演示数据或用户证言 | 占位标注待补，不替作者编造 |

## 样例片段

骨架之外给四份填好的成品，四类项目各一份：

- `examples/skill-readme-example.md` — 虚构技能包 `weekly-digest`：三条安装路径、触发语、兼容表、边界。
- `examples/cli-readme-example.md` — 虚构 CLI `repo-scan`：真实命令输出、参数表、配置、排错。
- `examples/app-readme-example.md` — 虚构内部系统 `ticket-flow`：架构图、分步启动带验证、角色权限表、部署。
- `examples/docs-readme-example.md` — 虚构合集 `api-review-notes`：分类索引、条目卡片、贡献规则。

每份都有英文版，且都通过了 `check_readme.py` 的全部检查。不确定某节该写多长、表格该几列，直接对照它们。

`examples/about-snippets.md` 则给了四类项目各一条成品 About 和对应 README 侧重：

- Agent 技能包
- CLI / 命令行工具
- 应用 / 管理系统 / 全栈项目
- 文档 / 模板 / 合集仓库

## 文件结构

```text
oss-readme-writer/
├── SKILL.md                        # 技能主定义
├── LICENSE                         # MIT 许可证
├── README.md                       # 本文件（中文）
├── README.en.md                    # 英文平行版本
├── CHANGELOG.md                    # 版本变更记录
├── CONTRIBUTING.md                 # 贡献指南：改块三步与提交前自检
├── blocks/
│   ├── manifest.json               # 块清单：归属、位置、触发条件
│   ├── common/                     # 公共块：header / toc / what / star-record / 致谢 / 许可证 / 页脚
│   ├── skill/                      # 技能包类型块（5）
│   ├── cli/                        # CLI 类型块（6，含排错）
│   ├── app/                        # 应用系统类型块（6）
│   ├── docs/                       # 文档合集类型块（5）
│   └── addons/                     # 条件附加块（14）：why / live-demo / benchmark / security /
│                                   #   ecosystem / community / roadmap / anti-features /
│                                   #   sponsors / citation / ci / faq / changelog / contributing
├── assets/
│   ├── hero.svg                    # 封面横幅
│   ├── type-map.svg                # 项目类型分型图
│   ├── block-choice.svg            # 选块决策图
│   ├── pipeline.svg                # 装配流程图
│   ├── block-stack.svg             # 块拼装示意图
│   ├── blueprint-layers.svg        # 章节分层图
│   ├── skill-anatomy.svg           # 技能包结构图
│   ├── app-architecture.svg        # 系统架构示意图
│   ├── docs-structure.svg          # 合集两层结构图
│   ├── illustration-rules.md       # 插画与图示规范
│   └── README-template.md          # 单文件兜底骨架
├── examples/
│   ├── cli-readme-example.md       # CLI 类成品 README 示例（中文）
│   ├── cli-readme-example.en.md    # 同上的英文版
│   ├── skill-readme-example.md     # 技能包类成品 README 示例（中文）
│   ├── skill-readme-example.en.md  # 同上的英文版
│   ├── app-readme-example.md       # 应用系统类成品示例（中文）
│   ├── app-readme-example.en.md    # 同上的英文版
│   ├── docs-readme-example.md      # 文档合集类成品示例（中文）
│   ├── docs-readme-example.en.md   # 同上的英文版
│   └── about-snippets.md           # 四类 About 成品样例
├── scripts/
│   ├── assemble_readme.py          # 块装配脚本
│   └── check_readme.py             # 交付前自检脚本
└── references/
    ├── block-system.md             # 块体系与装配规则
    ├── personal-style.md           # 风格基线
    ├── project-types.md            # 项目类型分型规则
    ├── readme-blueprint.md         # README 章节蓝图
    ├── about-and-topics.md         # About 与 topics 规范
    ├── checklist.md                # 交付前自查清单
    └── external-cases.md           # 外部标杆案例与致谢
```

## 交付前自检

发版前跑一遍，把「写完了但点开就坏」的问题一次拦完：

```bash
python scripts/check_readme.py --all .            # 一条命令跑完 README、双版平行、块库
python scripts/check_readme.py --readme README.md --peer README.en.md
python scripts/check_readme.py --about "中文描述 | English restatement"
python scripts/check_readme.py --topics agent-skill,markdown,readme
python scripts/check_readme.py --blocks blocks
```

| 检查 | 拦什么 |
| --- | --- |
| `--readme` | 残留占位符与块标记、图片断链、回到顶部锚点缺失、代码围栏未闭合、目录锚点对不上或漏节；风格项：图数超 6、徽章超 5、一级标题不唯一、代码块没标语言、表格列数错位 |
| `--peer` | 中英两版的标题层级、图数、表数不平行 |
| `--about` | 缺双语分隔、某段为空、超过 350 字符 |
| `--topics` | 非 kebab-case、禁用泛词 |
| `--blocks` | 块登记与文件不一致、双语段缺失或颠倒、占位符括号不成对、块头 id 对不上、可关块越界 |

全部通过输出 `RESULT: PASS`；有问题逐项列出，退出码为 1。骨架里没替换完的块占位符也会被拦下来。

## 致谢与参考

参照样本按项目类型分组，写哪一类就对照哪一组；完整清单见 `references/external-cases.md`。只借鉴结构与组织方式，不搬运原文、截图或素材。

**Agent 技能包 / 合集**

| 项目 | 维护方 | 借鉴点 |
| --- | --- | --- |
| claude-plugins-official | Anthropic 官方 | 官方目录：分类索引，每条标注能力与兼容工具 |
| agents | 社区（wshobson） | Markdown 一次写成适配多 Agent，agents/skills/commands 目录与兼容对照表 |
| awesome-agent-skills | 社区（VoltAgent） | 技能索引：分类条目 + 一句话说明 + 兼容工具 |

**CLI / 命令行工具**

| 项目 | 维护方 | 借鉴点 |
| --- | --- | --- |
| jq | jqlang 社区 | 命令 + 预期输出先行，示例贴近真实数据 |
| Homebrew | Homebrew 团队 | 一条命令安装，平台支持表，贡献与许可证写清 |

**应用 / 系统 / 框架库**

| 项目 | 维护方 | 借鉴点 |
| --- | --- | --- |
| Grafana | Grafana Labs | 截图视觉证明，插件生态，构建与贡献指南 |
| LibreChat | 社区（LibreChat-AI） | 自托管多用户：功能清单、环境依赖、分步启动与权限区分 |
| Django | Django 软件基金会 | 章节分层，安装、教程、文档、贡献各归其位 |
| React | Meta | 一句话定位，多安装方式并列，示例与文档汇聚 |

**文档 / 模板 / 合集**

| 项目 | 维护方 | 借鉴点 |
| --- | --- | --- |
| create-t3-app | t3-oss | 一条命令多包管理器并列，选型与后续文档入口清晰 |
| awesome-claude-code | 社区（hesreallyhim） | awesome 索引：分类条目 + 一句话说明，取用路径清晰 |

## 许可证

[MIT](LICENSE)。可自由使用、修改与再发布，保留版权声明即可。

Copyright 2026 YardonYan

<div align="center">

[回到顶部](#readme-top) · [English](README.en.md)

</div>
