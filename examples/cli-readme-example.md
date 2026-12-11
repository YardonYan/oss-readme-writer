<!-- 示例说明：repo-scan 是虚构项目，这份 README 只示范结构与写法，数字与输出均为示意。
     套用时换成真实信息；没有真实素材的地方直接删图，不占位空链接。 -->

<div align="center">

<a id="readme-top"></a>

<img src="../assets/hero.svg" alt="repo-scan 封面" width="100%" />

# repo-scan

> 一条命令扫完仓库门面：断链、失效锚点、过期徽章、目录错位，发版前不再靠肉眼点。

[![License: MIT](https://img.shields.io/badge/License-MIT-c96442.svg)](../LICENSE)
[![Version](https://img.shields.io/badge/Version-1.2.0-c96442.svg)]()
![Python](https://img.shields.io/badge/Python-3.10%2B-6b6964.svg)
![deps](https://img.shields.io/badge/deps-zero-6b6964.svg)

**中文** · [English](cli-readme-example.en.md)

</div>

## 目录

- [这是什么](#这是什么)
- [安装](#安装)
- [Quick Start](#quick-start)
- [常用用法](#常用用法)
- [配置](#配置)
- [常见问题排查](#常见问题排查)
- [边界](#边界)
- [许可证](#许可证)

## 这是什么

发版前的门面检查通常是这样做的：打开 README，把每张图点一遍，把每个目录锚点点一遍，再看徽章有没有过期。十几处链接，漏一处就是线上一个 404。

repo-scan 把这一步变成命令：

1. **扫链接** — 相对图片与文档链接逐个确认存在。
2. **扫锚点** — 目录锚点按 GitHub 规则重算后比对标题，包括中文标题。
3. **扫徽章** — 徽章里的版本号与仓库最新 tag 不一致时提示。
4. **给结论** — 全部通过退出 0，有问题逐条列出并退出 1，可直接接进 CI。

## 安装

```bash
pip install repo-scan
```

没装 pip 或用不惯 Python 包管理的，用单文件脚本：

```bash
curl -fsSL https://example.com/repo-scan.py -o repo-scan.py
python repo-scan.py --help
```

## Quick Start

在仓库根目录跑一次：

```bash
repo-scan .
```

```text
扫 2 个文件 / 42 个链接 / 13 个锚点
PASS  README.md
FAIL  docs/guide.md
  - 断链: ./images/setup.png
  - 锚点对不上: [配置](#配置说明)
退出码 1 · 用时 0.4s
```

## 常用用法

| 场景 | 命令 |
| --- | --- |
| 只扫某一个文件 | `repo-scan README.md` |
| 忽略第三方链接 | `repo-scan . --no-external` |
| 机器可读输出 | `repo-scan . --json` |
| 只报错不打印过程 | `repo-scan . --quiet` |

**参数**

| 参数 | 默认 | 说明 |
| --- | --- | --- |
| `--no-external` | 关 | 不请求外链，只查相对路径 |
| `--json` | 关 | 输出 JSON，便于接 CI |
| `--quiet` | 关 | 只打印失败项 |
| `--timeout` | 5 | 单条外链超时秒数 |

## 配置

| 配置项 | 必填 | 说明 |
| --- | --- | --- |
| `ignore` | 否 | 要跳过的路径，写进 `.reposcan`，一行一个 |
| `badge_tag` | 否 | 校验徽章版本时对照的 tag 前缀，默认 `v` |

```text
repo-scan/
├── checks/            # 链接、锚点、徽章三类检查
├── cli.py             # 命令行入口
└── .reposcan          # 可选配置
```

## 常见问题排查

| 现象 | 原因 | 处置 |
| --- | --- | --- |
| `command not found: repo-scan` | 装到了用户目录但 PATH 未包含 | `python -m repo_scan .` |
| 中文标题锚点误报 | 老版本按 ASCII 规则算锚点 | 升级：`pip install -U repo-scan` |
| 外链全部超时 | 网络受限，或目标站点限流 | `repo-scan . --no-external` |

<details>
<summary>以上都没解决时的排查顺序</summary>

1. 确认版本：`repo-scan --version`
2. 打开详细日志：`repo-scan . --verbose`
3. 最小复现：只扫 README：`repo-scan README.md`

</details>

## 边界

| 不适用 | 原因 |
| --- | --- |
| 私有仓库里的绝对链接 | 需要登录态，本工具不保存凭据 |
| JS 渲染后才出现的链接 | 只解析静态 Markdown 与 HTML |
| 图片内容本身是否正确 | 只确认文件存在，不判断图画得对不对 |

## 许可证

[MIT](../LICENSE)。可自由使用、修改与再发布，保留版权声明即可。

Copyright 2026 YardonYan

<div align="center">

[回到顶部](#readme-top) · [English](cli-readme-example.en.md)

</div>
