<div align="center">

<a id="readme-top"></a>

<img src="./assets/hero.svg" alt="oss-readme-writer 封面" width="100%" />

# oss-readme-writer

> 为要开源到 GitHub 的项目写 README、About 描述和 topics 标签，让不同仓库的门面读起来是同一个作者的手笔。

[![License: MIT](https://img.shields.io/badge/License-MIT-c96442.svg)](LICENSE)
[![Version](https://img.shields.io/badge/Version-1.0.0-c96442.svg)]()
![Markdown](https://img.shields.io/badge/format-markdown-6b6964.svg)
[![Zero runtime deps](https://img.shields.io/badge/deps-zero-6b6964.svg)]()

**中文** · [English](README.en.md)

</div>

## 目录

- [这是什么](#这是什么)
- [按项目类型分流](#按项目类型分流)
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

oss-readme-writer 是一套 Markdown 规范，给 AI Agent 写开源门面时套用：先判项目类型，再定 About，按蓝图成稿，最后跑自检。它本身不含可运行程序，是规则、模板、范例和一个零依赖校验脚本。

**流程**

1. **盘点素材** — 定位、特性、技术栈、运行方式、已知边界。
2. **判类型** — 归入技能包 / CLI / 应用系统 / 文档合集，确定章节侧重。
3. **先写 About** — 出双语描述和 topics，README 标语与之对齐。
4. **按蓝图成稿** — 套模板骨架逐节填充。
5. **自检** — 过口吻与视觉清单，标注待补项，不编造。

## 按项目类型分流

不同类型的仓库，读者和 README 重心不一样。动笔前先归类，再决定哪些章节详写、哪些折叠。

<p align="center">
<img src="./assets/type-map.svg" alt="四类项目 README 分型示意图" width="100%" />
</p>

| 类型 | 读者最关心 | README 重心 |
| --- | --- | --- |
| Agent 技能包 | 能不能装进常用 Agent、何时触发、产出什么、边界 | 触发场景 → 内含规则 → 三条安装路径 → 兼容工具 |
| CLI 工具 | 能不能一条命令跑通、常用怎么用、有什么参数 | 痛点 → 安装 → Quick Start（命令 + 输出）→ 示例 → 结构 |
| 应用 / 管理系统 | 怎么跑起来、技术栈架构、账号权限、如何部署 | 价值 → 架构依赖 → 分步启动 → 截图 → 部署配置 |
| 文档 / 合集 | 有哪些条目、各自做什么、怎么取用 | 分类索引 → 条目卡片 → 最小示例 → 贡献规则 |

分型细则、各类必备章节和典型误区，见 `references/project-types.md`。

## 核心能力

| 能力 | 说明 |
| --- | --- |
| README 蓝图 | 14 节组织顺序，每节写什么、怎么取舍；含 Star 记录可选节 |
| About 公式 | 中文定位 + 量化卖点 + 边界，英文同义复述；附正反例 |
| topics 规则 | 类型 / 兼容工具 / 主题 / 形态四类，kebab-case，附禁用泛词 |
| 风格基线 | 口吻纪律、去 AI 味黑话表、配色字体令牌、徽章与折叠规范 |
| 分型分流 | 四类项目各自的章节侧重、安装写法与 About 口径 |
| 范例片段 | 四类项目的 About 成品样例与最小输入输出对照 |
| 自检脚本 | 零依赖 Python 脚本，拦占位符、About 格式与 topics 违规 |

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
| 校验脚本 | ✅ | Python 3.10+，标准库实现 |
| 可执行产品 / CLI | ❌ | 本技能不提供可运行程序 |

**不适用场景**

| 场景 | 为什么不适用 |
| --- | --- |
| 项目内部设计文档、API 文档 | 只面向对外门面 |
| 博客正文、代码注释 | 不在 README / About 范围内 |
| 虚构截图、演示数据或用户证言 | 占位标注待补，不替作者编造 |

## 样例片段

`examples/about-snippets.md` 给了四类项目各一条成品 About 和对应 README 侧重，可直接对照改写：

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
├── assets/
│   ├── hero.svg                    # 封面横幅
│   ├── type-map.svg                # 项目类型分型图
│   └── README-template.md           # 可套用骨架模板
├── examples/
│   └── about-snippets.md           # 四类 About 成品样例
├── scripts/
│   └── check_readme.py             # 交付前自检脚本
└── references/
    ├── personal-style.md           # 风格基线
    ├── project-types.md            # 项目类型分型规则
    ├── readme-blueprint.md         # README 章节蓝图
    ├── about-and-topics.md         # About 与 topics 规范
    └── external-cases.md           # 外部标杆案例与致谢
```

## 交付前自检

发版前跑一遍脚本，拦住残留占位符、不合规的 About 和非标准 topics：

```bash
python scripts/check_readme.py --readme README.md
python scripts/check_readme.py --about "中文描述 | English restatement"
python scripts/check_readme.py --topics agent-skill,markdown,readme
```

全部通过输出 `RESULT: PASS`；有问题逐项列出，退出码为 1。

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
