<!-- 示例说明：api-review-notes 是虚构的合集项目，这份 README 示范「文档 / 模板 / 合集」类型的写法。
     条目数量、文件路径均为示意；条目卡片按真实发布时应配一张效果图。 -->

<div align="center">

<a id="readme-top"></a>

# api-review-notes

> 接口评审时反复被问的 41 个问题，按主题归档：每条一句话说清「该怎么做 + 为什么」，评审前扫一遍，少吵半小时。

[![License: MIT](https://img.shields.io/badge/License-MIT-c96442.svg)](../LICENSE)
[![Items](https://img.shields.io/badge/items-41-c96442.svg)]()
![type](https://img.shields.io/badge/type-checklist-6b6964.svg)
![lang](https://img.shields.io/badge/lang-zh--en-6b6964.svg)

**中文** · [English](docs-readme-example.en.md)

</div>

## 目录

- [这是什么](#这是什么)
- [怎么用](#怎么用)
- [分类索引](#分类索引)
- [条目卡片](#条目卡片)
- [最小示例](#最小示例)
- [怎么贡献](#怎么贡献)
- [边界](#边界)
- [许可证](#许可证)

## 这是什么

接口评审最常见的场面：一个命名争十分钟，报错格式各写各的，分页参数有的 `page` 有的 `offset`。这些问题都有成熟答案，只是没被记下来。

这里把 41 条整理成清单，分成四类：**命名与结构**、**错误与状态码**、**分页与过滤**、**版本与兼容**。每条只回答两件事：怎么做、为什么这么做。

## 怎么用

- **评审前**：按分类扫一遍，把会踩的挑出来，会前发给对方。
- **写接口时**：搜关键词，直接抄约定与示例。
- **新人上手**：从「命名与结构」读起，一天读完四类。

不需要安装，不需要构建，克隆或在线看都行。

```bash
git clone https://github.com/YardonYan/api-review-notes.git
```

## 分类索引

<p align="center">
<img src="../assets/docs-structure.svg" alt="合集结构：上层是分类索引表，下层是条目卡片" width="100%" />
</p>

| 类别 | 管什么 | 数量 | 代表条目 |
| --- | --- | --- | --- |
| 命名与结构 | 路径、字段、动词、复数 | 12 | 资源用复数名词 |
| 错误与状态码 | 错误体、4xx 与 5xx 边界 | 11 | 错误码不要复用 |
| 分页与过滤 | 游标与页码、排序、字段筛选 | 9 | 大列表用游标 |
| 版本与兼容 | 破坏性变更、弃用、灰度 | 9 | 用 header 标版本 |

## 条目卡片

每条一个文件，卡片固定五行：序号 → 一句话 → 反例 → 怎么做 → 标签。

**01 · 资源用复数名词**

`GET /users/{id}` 而不是 `GET /user/{id}`；集合与单体共用同一前缀，读者不用记两套。

标签：`命名` `REST` `高频争议`

---

**02 · 错误码不要复用**

同一个错误码在不同接口表示不同含义，客户端就没法统一处理。错误码与 HTTP 状态码分开维护。

标签：`错误处理` `可观测性`

---

**03 · 大列表用游标**

页码分页在数据插入时会重复或漏项；超过一万条的列表用游标，返回 `next_cursor`。

标签：`分页` `数据一致性`

## 最小示例

```http
GET /v1/orders?limit=20&cursor=eyJpZCI6MTAwfQ
```

```json
{
  "items": [],
  "next_cursor": "eyJpZCI6MTIwfQ",
  "has_more": true
}
```

约定：`items` 恒为数组，空结果返回 `[]` 而不是 `null`；`has_more` 比 `next_cursor` 是否为空更直观。

## 怎么贡献

1. 一个条目一个文件，放在对应分类目录下，文件名用英文短横线。
2. 文件头写：一句话结论、反例、怎么做、标签，四段缺一不可。
3. 提 PR 前自查：是否重复已有条目、是否给了可执行的写法、标签是否在既有标签表里。
4. 新增条目请在 PR 描述里附一个真实场景，说明这个问题在哪里出现过。

## 边界

- 只谈 HTTP + JSON 接口，不覆盖 gRPC、GraphQL 的专属约定。
- 结论偏工程实践，不引用具体公司内部规范。
- 语言以中文为主，条目末尾附英文一句话，不追求逐句翻译。

## 许可证

[MIT](../LICENSE)。可自由使用、修改与再发布，保留版权声明即可。

Copyright 2026 YardonYan

<div align="center">

[回到顶部](#readme-top) · [English](docs-readme-example.en.md)

</div>
