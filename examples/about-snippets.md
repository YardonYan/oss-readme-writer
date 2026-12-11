# 分类型 About 与 README 片段样例

本文件是 `references/project-types.md` 的配套示例。每条都是可对照的成品口径；数字、名称必须替换成真实项目内容，不照搬。

## 1. Agent Skill 技能包

**About**

> 把 Markdown 无损转成 Word 的技能：逐元素映射，附零缺失校验脚本，仅依赖 python-docx，适合周报、档案与使用说明交付。 | A Markdown-to-Word skill: element-by-element mapping with a zero-missing check script, depending only on python-docx.

**README 侧重**：触发场景 → 内含规则 → 三条安装路径（Agent 一句话装 / 手动 clone 到 skills 目录 / 贴 SKILL.md 兜底）→ 兼容工具目录表 → 边界。

**最小触发语示例**

```
把这份周报落成 Word，要求 Markdown 元素不丢。
```

## 2. CLI / 命令行工具

**About**

> 从 Markdown 或 YAML 目录树一键生成项目骨架，支持 --dry-run 预览与 --force 覆盖，跨 Linux、macOS、Windows。 | Generates a project skeleton from a Markdown or YAML tree, with --dry-run preview and --force overwrite, cross-platform.

**README 侧重**：痛点 → 包管理器安装 → Quick Start（命令 + 预期输出）→ 分场景用法 → 参数表 → 项目结构与测试。

**Quick Start 示例**

```bash
pip install your-cli
your-cli init structure.md
# 预期输出：列出将创建的文件与目录
```

## 3. 应用 / 管理系统 / 全栈项目

**About**

> 面向业务员的报价与订单管理后台：FastAPI + React + PostgreSQL，含附件交付、状态流转与权限区分，本地可分步启动。 | A quote and order admin: FastAPI + React + PostgreSQL, with attachment delivery, status flow and role-based access, runnable locally step by step.

**README 侧重**：痛点与价值 → 技术栈与架构图 → 环境依赖 → 后端/前端/数据库分步启动 → 演示截图 → 目录结构 → 配置与部署 → 测试与边界。

**启动步骤示例**

```bash
# 1. 启动数据库
docker compose up -d postgres
# 2. 后端
cd backend && pip install -r requirements.txt && uvicorn main:app
# 3. 前端
cd frontend && npm install && npm run dev
```

## 4. 文档 / 模板 / 合集仓库

**About**

> 前端单页模板合集：13 种版式，零依赖，浏览器直接打开，附五维评审清单与可复制 HTML 骨架。 | A collection of zero-dependency single-page web templates: 13 layouts, open directly in the browser, with a five-dimension review checklist and copyable HTML skeletons.

**README 侧重**：覆盖范围与条目数 → 分类索引表 → 条目卡片（图 + 一句话 + 标签）→ 最小示例 → 贡献规则。

## 通用自检

- 中文在前、英文在后，`|` 分隔；英文同义复述，不逐字翻译。
- 每条 About 至少一个可查证锚点：数量、格式、依赖或平台。
- 不放链接、emoji、口号形容词；数字来自真实代码或配置。
