<!-- Example note: ticket-flow is a fictional internal ticketing system. This README demonstrates
     the Application / admin system type. The architecture diagram is illustrative; screenshots
     and accounts are fake. Replace them with real, redacted ones before publishing. -->

<div align="center">

<a id="readme-top"></a>

# ticket-flow

> Moves tickets that used to live in a chat group into a system: who owns it, where it is stuck, how long it has been waiting—visible at a glance, no scrolling back through chat logs.

[![License: MIT](https://img.shields.io/badge/License-MIT-c96442.svg)](../LICENSE)
[![Version](https://img.shields.io/badge/Version-1.4.0-c96442.svg)]()
![stack](https://img.shields.io/badge/stack-React%20%2B%20FastAPI-6b6964.svg)
![status](https://img.shields.io/badge/status-beta-c96442.svg)

[中文](app-readme-example.md) · **English**

</div>

## Contents

- [What this is](#what-this-is)
- [Why this one](#why-this-one)
- [Stack and architecture](#stack-and-architecture)
- [Requirements](#requirements)
- [Run it locally](#run-it-locally)
- [Accounts and permissions](#accounts-and-permissions)
- [Demo](#demo)
- [Deploy](#deploy)
- [Security and data](#security-and-data)
- [Support](#support)
- [Scope](#scope)
- [License](#license)

## What this is

Tickets are handled like this today: a user posts in one group, the on-call person screenshots it into another, and the outcome is announced verbally. Three consequences—**nobody knows who owns it**, **nothing warns on overdue**, and **the monthly count cannot be reconciled**.

ticket-flow pulls that loop into one system:

1. **Intake** — one click turns a message into a ticket with its source and screenshot.
2. **Dispatch** — round-robin by skill group, manual reassignment allowed, all logged.
3. **Follow-up** — a reminder 30 minutes before the deadline, escalating to the team lead.
4. **Review** — weekly report by assignee, category and response time.

## Why this one

There are three options: keep the group chat plus a shared sheet, buy a SaaS helpdesk, or build one.

| Your situation | Recommendation |
| --- | --- |
| Tickets stay on the intranet, data cannot leave | Use ticket-flow; one machine with Docker Compose |
| Two or three people, under ten tickets a day | Stay on chat plus a sheet; migrate past ten |
| You need phone support and a call centre | This system only takes web forms; use a helpdesk product |

**Not for**: teams that need phones and multiple channels. One edition difference only—the community build has no LDAP login.

## Stack and architecture

<p align="center">
<img src="../assets/app-architecture.svg" alt="Architecture: the frontend calls the API, the API reads and writes the database and hands exports and notifications to a worker" width="100%" />
</p>

| Layer | Choice | Notes |
| --- | --- | --- |
| Frontend | React + Vite | List, detail and board pages; permissions down to buttons |
| API | FastAPI | Auth, state machine, audit log; the only writer to the database |
| Database | PostgreSQL 15 | Migrations via Alembic, never hand-edited |
| Worker | Redis + RQ | Exports, notifications, overdue checks; failures replayable |

## Requirements

| Dependency | Version | Required | Notes |
| --- | --- | --- | --- |
| Python | 3.11+ | ✅ | API and worker |
| Node.js | 20+ | ✅ | Frontend build |
| PostgreSQL | 15+ | ✅ | Primary database |
| Redis | 7+ | ❌ | Without it, notifications fall back to synchronous sending |

## Run it locally

Run in order; each step carries a check. Skipping steps is the first reason a newcomer cannot start it.

```bash
# 1 database
docker compose up -d db
psql "$DATABASE_URL" -c "select 1"        # expect one row with 1

# 2 migrations
cd api && alembic upgrade head
alembic current                            # expect the latest revision

# 3 API
uvicorn app.main:app --reload --port 8000
curl -s localhost:8000/health              # expect {"status":"ok"}

# 4 worker
rq worker default                          # expect Listening on default

# 5 frontend
cd web && npm i && npm run dev
```

Open `http://localhost:5173` and sign in with a test account.

## Accounts and permissions

| Role | Can see | Can change | Test account |
| --- | --- | --- | --- |
| Agent | Own tickets | Reply, change status | `agent@example.com` |
| Team lead | Team tickets | Reassign, escalate, export | `lead@example.com` |
| Admin | Everything | Roles and skill groups | `admin@example.com` |

Password is `demo1234` for local use only. Production seeds no accounts; the first start runs an init command instead.

## Demo

<!-- Real screenshots go here on publish: ticket list, detail drawer, overdue board. The example project has none, so text stands in. -->

- **Ticket list**: filters on the left (status / skill group / overdue), each row shows source, owner and time remaining.
- **Detail drawer**: slides in from the right with conversation, internal notes and a status timeline.
- **Overdue board**: hourly buckets, red for overdue, amber for due within 30 minutes.

Crop browser chrome, and caption each shot with the page and the path that reached it.

## Deploy

| Mode | Fits | Command |
| --- | --- | --- |
| Docker Compose | Single internal host | `docker compose up -d` |
| Manual | Teams already on Kubernetes | Build the image, apply the manifests under `deploy/` |

Three settings are mandatory in production: `DATABASE_URL`, `SESSION_SECRET`, `REDIS_URL`. The startup check rejects a default `SESSION_SECRET`.

## Security and data

| Topic | Detail |
| --- | --- |
| Report a vulnerability | `security@example.com`; first reply within 3 business days |
| Data handling | Everything stays in your own PostgreSQL; nothing is uploaded |
| Network access | Only the notifier calls a WeCom webhook, and it can be switched off |
| Attachments | Local disk or your own object storage, never an external CDN |

Known limit: attachments are not virus-scanned; add a layer before exposing this to the internet.

## Support

| I want to… | Go to | Typical wait |
| --- | --- | --- |
| Ask about deploy or config | Internal group, or an Issue | 1–2 business days |
| Report a bug | Issue, with `docker compose logs api` output | triaged weekly |
| Request a feature | Describe the situation in an Issue first | no date promised |

There are two maintainers, both on the business side; check the notes under `deploy/` first.

## Scope

| Not implemented / not applicable | Notes |
| --- | --- |
| Multi-channel intake (WeChat, email) | Web form only for now |
| Custom SLA formulas | Fixed at 4-hour response, 24-hour resolution |
| Multi-tenancy | Single-team deployment, no tenant isolation |
| Native mobile apps | Responsive pages, no native client |

## License

[MIT](../LICENSE). Free to use, modify and redistribute; keep the copyright notice.

Copyright 2026 YardonYan

<div align="center">

[Back to top](#readme-top) · [中文](app-readme-example.md)

</div>
