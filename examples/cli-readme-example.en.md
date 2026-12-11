<!-- Example note: repo-scan is a fictional project. This README only demonstrates structure
     and wording; numbers and output are illustrative. Replace with real information, and drop
     any figure you cannot back with a real asset. -->

<div align="center">

<a id="readme-top"></a>

<img src="../assets/hero.svg" alt="repo-scan cover" width="100%" />

# repo-scan

> One command to audit your repo front page: broken links, dead anchors, stale badges, misaligned table of contents.

[![License: MIT](https://img.shields.io/badge/License-MIT-c96442.svg)](../LICENSE)
[![Version](https://img.shields.io/badge/Version-1.2.0-c96442.svg)]()
![Python](https://img.shields.io/badge/Python-3.10%2B-6b6964.svg)
![deps](https://img.shields.io/badge/deps-zero-6b6964.svg)

[中文](cli-readme-example.md) · **English**

</div>

## Contents

- [What this is](#what-this-is)
- [Install](#install)
- [Quick start](#quick-start)
- [Everyday usage](#everyday-usage)
- [Configuration](#configuration)
- [Troubleshooting](#troubleshooting)
- [Scope](#scope)
- [License](#license)

## What this is

Checking the front page before a release usually means opening the README, clicking every image, clicking every table-of-contents entry, then squinting at badges. A dozen links, and one miss ships a 404.

repo-scan turns that into one command:

1. **Links** — every relative image and document link is confirmed to exist.
2. **Anchors** — TOC anchors are recomputed with GitHub's rules and compared to headings, CJK included.
3. **Badges** — flags a version badge that disagrees with the latest tag.
4. **Verdict** — exit 0 when clean, exit 1 with a list otherwise, so CI can gate on it.

## Install

```bash
pip install repo-scan
```

No pip, or you would rather not install a package:

```bash
curl -fsSL https://example.com/repo-scan.py -o repo-scan.py
python repo-scan.py --help
```

## Quick start

Run it at the repo root:

```bash
repo-scan .
```

```text
scanned 2 files / 42 links / 13 anchors
PASS  README.md
FAIL  docs/guide.md
  - broken link: ./images/setup.png
  - anchor mismatch: [Configuration](#config-guide)
exit 1 · 0.4s
```

## Everyday usage

| Scenario | Command |
| --- | --- |
| One file only | `repo-scan README.md` |
| Skip third-party links | `repo-scan . --no-external` |
| Machine-readable output | `repo-scan . --json` |
| Errors only | `repo-scan . --quiet` |

**Flags**

| Flag | Default | Notes |
| --- | --- | --- |
| `--no-external` | off | Do not request third-party URLs, relative paths only |
| `--json` | off | JSON output, convenient for CI |
| `--quiet` | off | Print failures only |
| `--timeout` | 5 | Per-link timeout in seconds |

## Configuration

| Setting | Required | Notes |
| --- | --- | --- |
| `ignore` | no | Paths to skip, one per line in `.reposcan` |
| `badge_tag` | no | Tag prefix used when checking badge versions, default `v` |

```text
repo-scan/
├── checks/            # link, anchor and badge checks
├── cli.py             # command-line entry
└── .reposcan          # optional config
```

## Troubleshooting

| Symptom | Cause | Fix |
| --- | --- | --- |
| `command not found: repo-scan` | Installed into a user directory missing from PATH | `python -m repo_scan .` |
| False anchor errors on CJK headings | Older build used ASCII-only anchor rules | `pip install -U repo-scan` |
| Every external link times out | Restricted network or the target site is rate limiting | `repo-scan . --no-external` |

<details>
<summary>If none of the above helps</summary>

1. Check the version: `repo-scan --version`
2. Turn on verbose logs: `repo-scan . --verbose`
3. Reduce to a minimal case: `repo-scan README.md`

</details>

## Scope

| Not covered | Why |
| --- | --- |
| Absolute links inside private repos | Needs a login session; this tool stores no credentials |
| Links only present after JS rendering | Parses static Markdown and HTML only |
| Whether an image actually looks right | Confirms the file exists, not the drawing |

## License

[MIT](../LICENSE). Free to use, modify and redistribute; keep the copyright notice.

Copyright 2026 YardonYan

<div align="center">

[Back to top](#readme-top) · [中文](cli-readme-example.md)

</div>
