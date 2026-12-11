<!-- 示例说明：ticket-flow 是虚构的内部工单系统，这份 README 示范「应用 / 管理系统」类型的写法。
     架构图为示意，截图与账号均为假数据；实际发布时换成真实截图与脱敏账号。 -->

<div align="center">

<a id="readme-top"></a>

# ticket-flow

> 把客服群里口头流转的工单收进系统：谁接的、卡在哪、超时多久，一眼看到，不再靠翻聊天记录。

[![License: MIT](https://img.shields.io/badge/License-MIT-c96442.svg)](../LICENSE)
[![Version](https://img.shields.io/badge/Version-1.4.0-c96442.svg)]()
![stack](https://img.shields.io/badge/stack-React%20%2B%20FastAPI-6b6964.svg)
![status](https://img.shields.io/badge/status-beta-c96442.svg)

**中文** · [English](app-readme-example.en.md)

</div>

## 目录

- [这是什么](#这是什么)
- [技术栈与架构](#技术栈与架构)
- [环境依赖](#环境依赖)
- [本地启动](#本地启动)
- [账号与权限](#账号与权限)
- [演示](#演示)
- [部署](#部署)
- [边界](#边界)
- [许可证](#许可证)

## 这是什么

客服工单现在这样流转：用户在群里说一句，值班同学截图发到另一个群，处理完再口头同步。三个后果——**谁在处理没人知道**、**超时没有提醒**、**月底对不出量**。

ticket-flow 把这条链路收进一个系统：

1. **接入** — 用户消息一键转工单，自动带来源与截图。
2. **分派** — 按技能组轮询分配，可手动改派，留痕。
3. **跟进** — 超时前 30 分钟提醒，升级到组长。
4. **复盘** — 按人、按类型、按响应时长出周报。

## 技术栈与架构

<p align="center">
<img src="../assets/app-architecture.svg" alt="系统架构：前端调用 API，API 读写数据库并把导出、通知交给后台任务" width="100%" />
</p>

| 层 | 选型 | 说明 |
| --- | --- | --- |
| 前端 | React + Vite | 工单列表、详情、看板三页，权限控制到按钮 |
| API | FastAPI | 鉴权、状态机、审计日志，唯一写库入口 |
| 数据库 | PostgreSQL 15 | 迁移用 Alembic，不手改表 |
| 后台任务 | Redis + RQ | 导出、通知、超时检查，失败可重放 |

## 环境依赖

| 依赖 | 版本 | 必需 | 说明 |
| --- | --- | --- | --- |
| Python | 3.11+ | ✅ | API 与后台任务 |
| Node.js | 20+ | ✅ | 前端构建 |
| PostgreSQL | 15+ | ✅ | 主库 |
| Redis | 7+ | ❌ | 不装则通知退化为同步发送 |

## 本地启动

按顺序执行，每步都有一条验证方式；跳步是跑不起来的第一原因。

```bash
# 1 数据库
docker compose up -d db
psql "$DATABASE_URL" -c "select 1"        # 期望输出一行 1

# 2 迁移
cd api && alembic upgrade head
alembic current                            # 期望显示最新 revision

# 3 API
uvicorn app.main:app --reload --port 8000
curl -s localhost:8000/health              # 期望 {"status":"ok"}

# 4 后台任务
rq worker default                          # 期望打印 Listening on default

# 5 前端
cd web && npm i && npm run dev
```

打开 `http://localhost:5173`，用测试账号登录。

## 账号与权限

| 角色 | 能看 | 能改 | 测试账号 |
| --- | --- | --- | --- |
| 客服 | 自己的工单 | 回复、改状态 | `agent@example.com` |
| 组长 | 本组工单 | 改派、升级、导出 | `lead@example.com` |
| 管理员 | 全部 | 角色与技能组配置 | `admin@example.com` |

密码统一为 `demo1234`，仅限本地环境；生产环境不预置账号，首次启动走初始化命令。

## 演示

<!-- 实际发布时此处放 3 张真实截图：工单列表、详情抽屉、超时看板；示例项目无截图，故以文字说明代替 -->

- **工单列表**：左侧筛选（状态 / 技能组 / 超时），右侧每行显示来源、当前处理人、剩余时长。
- **详情抽屉**：右侧滑出，含对话记录、内部备注、状态流转时间线。
- **超时看板**：按小时分桶，红色是已超时，橙色是 30 分钟内到期。

截图请裁掉与内容无关的浏览器边框，标注对应页面与操作路径。

## 部署

| 方式 | 适用 | 命令 |
| --- | --- | --- |
| Docker Compose | 单机内网 | `docker compose up -d` |
| 手动部署 | 已有 K8s 的团队 | 构建镜像后按 `deploy/` 下的清单应用 |

生产必须设置的三项：`DATABASE_URL`、`SESSION_SECRET`、`REDIS_URL`。`SESSION_SECRET` 不要用默认值，启动时会校验并拒绝。

## 边界

| 未实现 / 不适用 | 说明 |
| --- | --- |
| 多渠道接入（微信、邮件） | 目前只接网页表单 |
| 工单 SLA 自定义公式 | 固定为 4 小时响应、24 小时解决 |
| 多租户隔离 | 单团队部署，不考虑租户隔离 |
| 移动端原生 App | 页面做了响应式，未做原生客户端 |

## 许可证

[MIT](../LICENSE)。可自由使用、修改与再发布，保留版权声明即可。

Copyright 2026 YardonYan

<div align="center">

[回到顶部](#readme-top) · [English](app-readme-example.en.md)

</div>
