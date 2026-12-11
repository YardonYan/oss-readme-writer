<!-- Example note: weekly-digest is a fictional project. This README demonstrates the
     Agent skill package type. Numbers, output and compatibility rows are illustrative. -->

<div align="center">

<a id="readme-top"></a>

# weekly-digest

> Turns a week of scattered meeting notes, chats and commits into a weekly report you can send as-is, with a fixed shape so you never re-format it again.

[![License: MIT](https://img.shields.io/badge/License-MIT-c96442.svg)](../LICENSE)
[![Version](https://img.shields.io/badge/Version-0.9.0-c96442.svg)]()
![format](https://img.shields.io/badge/format-SKILL.md-6b6964.svg)
![deps](https://img.shields.io/badge/deps-none-6b6964.svg)

[中文](skill-readme-example.md) · **English**

</div>

## Contents

- [What this is](#what-this-is)
- [What is inside](#what-is-inside)
- [Install](#install)
- [How it triggers](#how-it-triggers)
- [What the output looks like](#what-the-output-looks-like)
- [Compatibility](#compatibility)
- [Scope](#scope)
- [License](#license)

## What this is

First, what it is not: **not a general summariser**, and it does no live transcription. It does one thing—on Friday, fold scattered material into one weekly report with a fixed skeleton.

<p align="center">
<img src="../assets/skill-anatomy.svg" alt="Skill package anatomy: SKILL.md for triggers and flow, references for detail, assets for templates, scripts for tools" width="100%" />
</p>

## What is inside

| Item | Count | Notes |
| --- | --- | --- |
| Workflow rules | 6 steps | collect → dedupe → group → distil → format → self-check |
| Writing rules | 1 file | what counts as progress, risk, and what to leave out |
| Report templates | 2 | short (5 lines) and detailed (grouped by project) |
| Examples | 3 cases | how to handle incomplete input |

## Install

Three paths, in order of preference:

1. **One-line install**: hand the repo URL to your agent and let it read `SKILL.md`.
2. **Clone into the skills directory**:

   ```bash
   git clone https://github.com/YardonYan/weekly-digest.git ~/.claude/skills/weekly-digest
   ```

3. **No skill loading**: paste `SKILL.md` into your project rules or system prompt. Same result, minus automatic triggering.

| Tool | Skills directory |
| --- | --- |
| Claude Code | `~/.claude/skills/` |
| Generic agent platform | the "skills / rules" folder in settings |

## How it triggers

No commands to memorise; these phrasings hit it:

- "Write this week's report for me"
- "Turn these meeting notes into a weekly report"
- "Summarise what I did last week"

It does not trigger for daily reports, project retrospectives or external updates—those are out of scope.

## What the output looks like

```markdown
## Progress
- Quote system: unified the size convention, backfilled historical data

## Risks and blockers
- Design handoff: waiting on the client's second round, 3 days late

## Next week
- Finish the permissions module integration
```

Five lines maximum for the short template; switch to the detailed one when grouping by project. Subtitles carry project names, no bullet piles.

## Compatibility

| Environment | Supported | Notes |
| --- | --- | --- |
| Agents with skill loading | ✅ | Reads `SKILL.md` and `references/` |
| Prompt-only platforms | ✅ | Paste `SKILL.md`, fetch templates manually |
| Environments without file access | ❌ | Needs to read source material |
| Live meeting transcription | ❌ | Out of scope |

## Scope

- Missing material is reported as "what is missing"; nothing is invented.
- It groups what you give it; it does not judge whether progress is good.
- Output is Markdown; no Word layout, no sending.

## License

[MIT](../LICENSE). Free to use, modify and redistribute; keep the copyright notice.

Copyright 2026 YardonYan

<div align="center">

[Back to top](#readme-top) · [中文](skill-readme-example.md)

</div>
