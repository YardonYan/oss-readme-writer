<div align="center">

<a id="readme-top"></a>

<img src="./assets/hero.svg" alt="oss-readme-writer cover" width="100%" />

# oss-readme-writer

> A Markdown skill for AI agents that writes READMEs, About descriptions and topics for open-source repositories, so every repo reads like it came from the same author.

[![License: MIT](https://img.shields.io/badge/License-MIT-c96442.svg)](LICENSE)
[![Version](https://img.shields.io/badge/Version-1.5.0-c96442.svg)]()
![Markdown](https://img.shields.io/badge/format-markdown-6b6964.svg)
[![Zero runtime deps](https://img.shields.io/badge/deps-zero-6b6964.svg)]()

[中文](README.md) · **English**

</div>

## Contents

- [What this is](#what-this-is)
- [Split by project type](#split-by-project-type)
- [Block assembly](#block-assembly)
- [Core capabilities](#core-capabilities)
- [Install and use](#install-and-use)
- [Sample snippets](#sample-snippets)
- [Structure](#structure)
- [Pre-release check](#pre-release-check)
- [Acknowledgments](#acknowledgments)
- [License](#license)

## What this is

Common pain points when writing repo-facing docs:

- **Inconsistent voice**: each README drifts in phrasing, badges and headings.
- **Adjective-heavy copy**: lots of "powerful, modern, empowering" with no concrete payoff.
- **Disconnected presentation**: the README, About line and topics do not line up.
- **One template for everything**: skills, CLIs, admin systems and collections are read for different reasons.

oss-readme-writer is a set of Markdown rules plus a block library that an AI agent applies when drafting open-source presentation copy: classify the project, assemble a skeleton from blocks, fix the About, fill it in, then run the self-check. It ships no runnable program—rules, 43 composable blocks, examples and two zero-dependency scripts.

**Workflow**

1. **Gather material** — positioning, features, stack, run steps, boundaries.
2. **Classify** — skill package / CLI / application / collection, and set the section emphasis.
3. **Assemble blocks** — common blocks plus type blocks plus conditional add-ons, in both languages.
4. **Write the About first** — bilingual description and topics, aligned with the README headline.
5. **Fill it in** — replace every placeholder block by block, add diagrams and tables.
6. **Check and deliver** — pass the tone and visual checklist; mark pending items, do not invent facts.

## Split by project type

Different repositories answer different questions from their readers. Classify first, then decide which sections go deep and which collapse.

<p align="center">
<img src="./assets/type-map.svg" alt="README breakdown across four project types" width="100%" />
</p>

| Type | What readers want | README emphasis |
| --- | --- | --- |
| Agent skill package | Does it load in my agent, when does it trigger, what does it output, where are the limits | Trigger scenario → bundled rules → three install paths → compatible tools |
| CLI tool | One command to get running, everyday usage, what to do when it errors | Pain point → install → quick start (command + output) → usage → configuration → troubleshooting |
| Application / admin system | How to run it, stack and architecture, access, deployment | Value → architecture and dependencies → step-by-step startup → screenshots → deploy config |
| Documentation / collection | What entries exist, what each does, how to reuse | Index tables → entry cards → minimal example → contribution rules |

Full rules, required sections and common mistakes are in `references/project-types.md`.

## Block assembly

One template for every project writes the wrong thing. So the README is split into blocks: common blocks for the head and tail, type blocks for the body of each project kind, add-ons when a condition holds, and one conditional block that is only mounted when it earns its place.

**Classify first, then take the blocks**

<p align="center">
<img src="./assets/block-choice.svg" alt="Block choice: each of the four project kinds takes its own type block set, with add-ons and conditional blocks stacked on top" width="100%" />
</p>

**Assembly flow**

<p align="center">
<img src="./assets/pipeline.svg" alt="Block assembly flow: gather material, classify, pick blocks, fill in, check and deliver" width="100%" />
</p>

**How four kinds of blocks become one README**

<p align="center">
<img src="./assets/block-stack.svg" alt="Block library assembly: common, type and add-on blocks combined into one README" width="100%" />
</p>

| Kind | Count | What it does | Examples |
| --- | --- | --- | --- |
| Common | 6 | Head and tail skeleton every repo needs | `header` `toc` `what` `acknowledgements` `license` `footer` |
| Type | 5–6 each | Body skeleton for each of the four project kinds, 22 in total; the CLI troubleshooting block can be skipped | `skill-install` `cli-quickstart` `cli-troubleshoot` `app-start` `docs-index` |
| Add-on | 14 | Mounted only when the repo qualifies; slots are head / early / body / tail | `why` `live-demo` `benchmark` `security` `ecosystem` `community` `roadmap` `anti-features` `sponsors` `citation` `ci` `faq` `changelog` `contributing` |
| Conditional | 1 | Mounted only above a threshold | `star-record` |

**One command builds the skeleton**

```bash
python scripts/assemble_readme.py --list
python scripts/assemble_readme.py --type skill
python scripts/assemble_readme.py --type cli --lang en --addons ci,benchmark,community
python scripts/assemble_readme.py --type app --star-record --out README.skeleton.md
python scripts/assemble_readme.py --type cli --skip cli-troubleshoot
```

The table of contents is generated from the level-two headings of the assembled blocks, with anchors derived from GitHub's rules; skipped or unmounted blocks are explained on stderr.

**Conditional block example: Star history**

A star trend chart is not decoration. Mount it when at least one condition holds: 100 stars or more; the repo has been public for three months and is still growing; or it is a collection or index, where the curve is itself the proof of adoption and 50 is enough. Below the threshold the whole block is dropped—an empty curve at zero stars looks worse than no curve. This repo was created today with zero stars, so its own README has no such section.

The block inventory and assembly order live in `blocks/manifest.json`; the rules are in `references/block-system.md`.

## Core capabilities

| Capability | What it gives you |
| --- | --- |
| Block library | 43 composable blocks: 6 common, 22 type, 14 add-on, 1 conditional; both languages live in the same file so they stay parallel |
| Add-on criteria | The 14 add-ons were chosen by how often they appear across 30 high-star repos; the frequency table and the rejected ones are in the case notes |
| Assembly script | Builds a skeleton by type, language and add-ons, generates the table of contents, skippable blocks dropped with --skip, zero dependencies |
| README blueprint | A 14-section order, with what to write and what to trade off; includes the Star history thresholds |
| About formula | Chinese positioning + quantified selling points + boundary, English restated; good/bad examples |
| Topics rules | Type / compatible tools / topic / form categories, kebab-case, with banned generic terms |
| Style baseline | Tone discipline, AI-jargon table, color and font tokens, badge and collapsible conventions |
| Type breakdown | Section emphasis, which blocks to use, common mistakes and benchmarks for four project kinds |
| Illustration rules | The 2–6 figure cap and its logic, figure ordering, hand-written SVG spec, screenshot discipline, banned patterns |
| Example snippets | One finished README per project type (bilingual), plus About samples for all four |
| Pre-release checklist | Six groups of tick items; ⚙ ones are enforced by the script, the rest are human |
| Check script | Zero-dependency Python script that flags broken links, dead anchors, misaligned TOC, figure and badge overflow, unequal zh/en structure, block registry drift, About and topics issues |

**Sections are layered, not ordered by what the author remembered to write**

<p align="center">
<img src="./assets/blueprint-layers.svg" alt="Section blueprint layers: 30-second judgement, 3-minute verification, details for actual use" width="100%" />
</p>

## Install and use

### Mount as an agent skill

Copy the folder into your agent's skills directory, or link it; the harness discovers `SKILL.md` per its own mechanism.

```bash
cp -R oss-readme-writer /path/to/your/skills/
```

### Read directly

You can also open the files under `references/` and follow the rules without mounting.

**Support matrix**

| Environment / form | Support | Notes |
| --- | --- | --- |
| Agent skill loading | ✅ | Harness reads `SKILL.md` and its referenced files |
| Plain Markdown reading | ✅ | Zero runtime dependencies, editable in any editor |
| Assembly script | ✅ | Python 3.10+, standard library only, builds skeletons by type |
| Check script | ✅ | Python 3.10+, standard library only |
| Runnable product / CLI | ❌ | This skill ships no executable program |

**Out of scope**

| Scenario | Why it does not fit |
| --- | --- |
| Internal design docs, API docs | The skill targets public-facing presentation only |
| Blog posts, code comments | Outside README / About scope |
| Fabricated screenshots, demo data or testimonials | Missing pieces stay marked as pending; nothing is invented |

## Sample snippets

Four finished examples, one per project type:

- `examples/skill-readme-example.md` — fictional skill `weekly-digest`: three install paths, trigger phrasing, compatibility, scope.
- `examples/cli-readme-example.md` — fictional CLI `repo-scan`: real command output, flags, configuration, troubleshooting.
- `examples/app-readme-example.md` — fictional internal system `ticket-flow`: architecture, step-by-step startup with checks, role table, deploy.
- `examples/docs-readme-example.md` — fictional collection `api-review-notes`: category index, entry cards, contribution rules.

Each ships an English version and passes every `check_readme.py` check. When you are unsure how long a section should be or how many columns a table needs, read them side by side.

`examples/about-snippets.md` holds a finished About and its README emphasis for each of the four types, ready to adapt:

- Agent skill package
- CLI / command-line tool
- Application / admin / full-stack project
- Documentation / template / collection

## Structure

```text
oss-readme-writer/
├── SKILL.md                        # Skill entry
├── LICENSE                         # MIT license
├── README.md                       # Chinese version
├── README.en.md                    # This file (English)
├── CHANGELOG.md                    # Version history
├── CONTRIBUTING.md                 # Contribution guide: three steps to add a block
├── blocks/
│   ├── manifest.json               # Block inventory: group, slot, conditions
│   ├── common/                     # Common blocks: header / toc / what / star-record / acknowledgements / license / footer
│   ├── skill/                      # Skill package blocks (5)
│   ├── cli/                        # CLI blocks (6, troubleshooting included)
│   ├── app/                        # Application blocks (6)
│   ├── docs/                       # Documentation and collection blocks (5)
│   └── addons/                     # Conditional add-ons (14): why / live-demo / benchmark /
│                                   #   security / ecosystem / community / roadmap / anti-features /
│                                   #   sponsors / citation / ci / faq / changelog / contributing
├── assets/
│   ├── hero.svg                    # Cover banner
│   ├── type-map.svg                # Project type breakdown diagram
│   ├── block-choice.svg            # Block choice diagram
│   ├── pipeline.svg                # Assembly flow diagram
│   ├── block-stack.svg             # Block assembly diagram
│   ├── blueprint-layers.svg        # Section layering diagram
│   ├── skill-anatomy.svg           # Skill package anatomy diagram
│   ├── app-architecture.svg        # System architecture diagram
│   ├── docs-structure.svg          # Collection two-layer diagram
│   ├── illustration-rules.md       # Illustration and diagram rules
│   └── README-template.md          # Single-file fallback skeleton
├── examples/
│   ├── cli-readme-example.md       # Finished CLI README (Chinese)
│   ├── cli-readme-example.en.md    # Same example in English
│   ├── skill-readme-example.md     # Finished skill package README (Chinese)
│   ├── skill-readme-example.en.md  # Same example in English
│   ├── app-readme-example.md       # Finished application README (Chinese)
│   ├── app-readme-example.en.md    # Same example in English
│   ├── docs-readme-example.md      # Finished collection README (Chinese)
│   ├── docs-readme-example.en.md   # Same example in English
│   └── about-snippets.md           # Finished About samples per type
├── scripts/
│   ├── assemble_readme.py          # Block assembly script
│   └── check_readme.py             # Pre-release validation script
└── references/
    ├── block-system.md             # Block system and assembly rules
    ├── personal-style.md           # Style baseline
    ├── project-types.md            # Project type rules
    ├── readme-blueprint.md         # README section blueprint
    ├── about-and-topics.md         # About and topics rules
    ├── checklist.md                # Pre-release checklist
    └── external-cases.md           # External benchmark cases and attribution
```

## Pre-release check

Run these before publishing to catch the "looks finished, breaks when opened" class of issues in one pass:

```bash
python scripts/check_readme.py --all .            # one command: README, zh/en parity, block library
python scripts/check_readme.py --readme README.md --peer README.en.md
python scripts/check_readme.py --about "中文描述 | English restatement"
python scripts/check_readme.py --topics agent-skill,markdown,readme
python scripts/check_readme.py --blocks blocks
```

| Check | What it catches |
| --- | --- |
| `--readme` | Leftover placeholders and block markers, broken image links, missing back-to-top anchor, unclosed code fences, TOC anchors that miss or skip a section; style: more than 6 figures, more than 5 badges, not exactly one H1, unlabelled code fence, table header and separator with different column counts |
| `--peer` | Chinese and English versions drifting apart in heading levels, image count or table count |
| `--about` | Missing bilingual separator, an empty half, more than 350 characters |
| `--topics` | Non kebab-case names, banned generic words |
| `--blocks` | Registry and files out of sync, missing or reordered language sections, unbalanced placeholders, block header id mismatch, optional block not in its type |

It prints `RESULT: PASS` when clean, and lists every issue with exit code 1 otherwise. Unreplaced block placeholders left in a skeleton are flagged too.

## Acknowledgments

References are grouped by project type; match the group to what you are writing. The full list is in `references/external-cases.md`. Only organization and expression are referenced; no original text, screenshots or assets are copied.

**Agent Skill / Collection**

| Project | Maintainer | What was borrowed |
| --- | --- | --- |
| claude-plugins-official | Anthropic official | Official directory: indexed by category, each entry notes its capability and compatible tools |
| agents | Community (wshobson) | Written once in Markdown for many agents; agents/skills/commands layout with a compatibility table |
| awesome-agent-skills | Community (VoltAgent) | Skill index: categorized entries, one-line note, compatible tools |

**CLI / Command-line Tool**

| Project | Maintainer | What was borrowed |
| --- | --- | --- |
| jq | jqlang community | Command plus expected output first, examples on real data |
| Homebrew | Homebrew team | One-command install, platform support table, explicit contribution and license |

**Application / System / Framework**

| Project | Maintainer | What was borrowed |
| --- | --- | --- |
| Grafana | Grafana Labs | Screenshot proof, plugin ecosystem, build and contribution guide |
| LibreChat | Community (LibreChat-AI) | Self-hosted multi-user: feature list, dependencies, step-by-step startup and roles |
| Django | Django Software Foundation | Layered sections; install, tutorial, docs and contribution in their own places |
| React | Meta | One-line positioning; parallel install paths; examples and docs in one place |

**Documentation / Template / Collection**

| Project | Maintainer | What was borrowed |
| --- | --- | --- |
| create-t3-app | t3-oss | One command across package managers; setup choices and follow-up docs entry |
| awesome-claude-code | Community (hesreallyhim) | Awesome index: categorized entries with a one-line note and clear reuse path |

## License

[MIT](LICENSE). Use, modify and redistribute freely; keep the copyright notice.

Copyright 2026 YardonYan

<div align="center">

[Back to top](#readme-top) · [中文](README.md)

</div>
