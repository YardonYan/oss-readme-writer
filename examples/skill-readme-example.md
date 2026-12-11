<!-- 示例说明：weekly-digest 是虚构项目，这份 README 示范 Agent 技能包类型的写法。
     数字、输出与兼容表均为示意，套用时换成真实信息。 -->

<div align="center">

<a id="readme-top"></a>

# weekly-digest

> 把一周零散的会议记录、聊天和提交整理成一份能直接发出去的周报，格式固定，不用每次重排。

[![License: MIT](https://img.shields.io/badge/License-MIT-c96442.svg)](../LICENSE)
[![Version](https://img.shields.io/badge/Version-0.9.0-c96442.svg)]()
![format](https://img.shields.io/badge/format-SKILL.md-6b6964.svg)
![deps](https://img.shields.io/badge/deps-none-6b6964.svg)

**中文** · [English](skill-readme-example.en.md)

</div>

## 目录

- [这是什么](#这是什么)
- [内含什么](#内含什么)
- [安装](#安装)
- [怎么触发](#怎么触发)
- [产出长什么样](#产出长什么样)
- [兼容与不支持](#兼容与不支持)
- [边界](#边界)
- [许可证](#许可证)

## 这是什么

先说清它不是什么：**不是通用摘要器**，也不做会议纪要的实时转写。它只解决一件事——每周五把分散在各处的素材，按固定骨架收成一份周报。

<p align="center">
<img src="../assets/skill-anatomy.svg" alt="技能包组成：SKILL.md 定义触发与流程，references 放细则，assets 放模板，scripts 放工具" width="100%" />
</p>

## 内含什么

| 内容 | 数量 | 说明 |
| --- | --- | --- |
| 流程规则 | 6 步 | 收集 → 去重 → 归类 → 提炼 → 排版 → 自检 |
| 写作口径 | 1 份 | 什么算进展、什么算风险、不写什么 |
| 周报模板 | 2 套 | 简版（5 行）、详版（按项目分组） |
| 示例 | 3 段 | 输入不完整的三种情况怎么处理 |

## 安装

三条路径，按推荐顺序试：

1. **一句话安装**：把仓库地址给 Agent，让它读 `SKILL.md` 后按流程执行。
2. **clone 到技能目录**：

   ```bash
   git clone https://github.com/YardonYan/weekly-digest.git ~/.claude/skills/weekly-digest
   ```

3. **不支持技能加载时**：把 `SKILL.md` 全文贴进项目规则或系统提示词，效果相同，只是不会自动触发。

| 工具 | 技能目录 |
| --- | --- |
| Claude Code | `~/.claude/skills/` |
| 通用 Agent 平台 | 平台设置里的「技能 / 规则」目录 |

## 怎么触发

不用记命令，说到这几类话就会命中：

- 「帮我写这周的周报」
- 「把这些会议记录整理成周报」
- 「上周做了什么，汇总一下发我」

不命中的情况：让你写日报、写项目复盘、写对外汇报——这些不是它的范围。

## 产出长什么样

```markdown
## 本周进展
- 报价系统：完成尺寸口径统一，历史数据已回填

## 风险与阻塞
- 设计交付：等待客户确认第二轮稿，已延迟 3 天

## 下周计划
- 完成权限模块联调
```

简版 5 行封顶；要按项目展开时用详版模板，副标题用项目名，不堆 bullet。

## 兼容与不支持

| 环境 | 支持 | 说明 |
| --- | --- | --- |
| 支持技能加载的 Agent | ✅ | 读 `SKILL.md` 与 `references/` |
| 只能贴提示词的平台 | ✅ | 贴 `SKILL.md`，模板手动取 |
| 无文件读写能力的环境 | ❌ | 需要读取素材文件 |
| 实时会议转写 | ❌ | 不在范围内 |

## 边界

- 素材缺失时会明确列出「缺什么」，不猜内容填空。
- 不替你判断进展好坏，只按你给的素材归类。
- 输出是 Markdown，不做 Word 排版与发送。

## 许可证

[MIT](../LICENSE)。可自由使用、修改与再发布，保留版权声明即可。

Copyright 2026 YardonYan

<div align="center">

[回到顶部](#readme-top) · [English](skill-readme-example.en.md)

</div>
