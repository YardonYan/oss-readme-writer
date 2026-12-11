<!-- Example note: api-review-notes is a fictional collection. This README demonstrates the
     Documentation / collection type. Item counts and paths are illustrative; on publish each
     entry card should carry a real figure. -->

<div align="center">

<a id="readme-top"></a>

# api-review-notes

> The 41 questions that keep coming up in API reviews, filed by topic: each one says what to do and why in a sentence, so you can skim before a review and save half an hour of argument.

[![License: MIT](https://img.shields.io/badge/License-MIT-c96442.svg)](../LICENSE)
[![Items](https://img.shields.io/badge/items-41-c96442.svg)]()
![type](https://img.shields.io/badge/type-checklist-6b6964.svg)
![lang](https://img.shields.io/badge/lang-zh--en-6b6964.svg)

[中文](docs-readme-example.md) · **English**

</div>

## Contents

- [What this is](#what-this-is)
- [How to use it](#how-to-use-it)
- [Index by category](#index-by-category)
- [Entry cards](#entry-cards)
- [Minimal example](#minimal-example)
- [How to contribute](#how-to-contribute)
- [Scope](#scope)
- [License](#license)

## What this is

The usual API review: ten minutes arguing about a name, error bodies shaped differently in every service, pagination that takes `page` in one place and `offset` in another. These questions have settled answers—they just were never written down.

Here are 41 of them, in four groups: **naming and shape**, **errors and status codes**, **pagination and filtering**, **versioning and compatibility**. Each entry answers two things only: what to do, and why.

## How to use it

- **Before a review**: skim by category, pull the ones likely to bite, send them ahead.
- **While writing an endpoint**: search a keyword, copy the convention and example.
- **Onboarding**: start with naming and shape; the four groups take a day.

No install, no build. Clone it or read it online.

```bash
git clone https://github.com/YardonYan/api-review-notes.git
```

## Index by category

<p align="center">
<img src="../assets/docs-structure.svg" alt="Collection structure: an index table on top, entry cards below" width="100%" />
</p>

| Category | Covers | Count | Representative entry |
| --- | --- | --- | --- |
| Naming and shape | Paths, fields, verbs, plurals | 12 | Plural nouns for resources |
| Errors and status codes | Error body, 4xx vs 5xx | 11 | Never reuse an error code |
| Pagination and filtering | Cursor vs page, sorting, field filters | 9 | Cursor for large lists |
| Versioning and compatibility | Breaking changes, deprecation, rollout | 9 | Version in a header |

## Entry cards

One file per entry; each card has five fixed lines: number, one sentence, counter-example, what to do, tags.

**01 · Plural nouns for resources**

`GET /users/{id}`, not `GET /user/{id}`; collection and item share one prefix, so readers learn one pattern.

Tags: `naming` `REST` `hotly debated`

---

**02 · Never reuse an error code**

If the same code means different things in different endpoints, clients cannot handle it uniformly. Keep error codes separate from HTTP status codes.

Tags: `errors` `observability`

---

**03 · Cursor for large lists**

Offset pagination duplicates or skips rows when data is inserted; past ten thousand rows, use a cursor and return `next_cursor`.

Tags: `pagination` `consistency`

## Minimal example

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

Conventions: `items` is always an array—empty means `[]`, never `null`; `has_more` is clearer than testing whether `next_cursor` is empty.

## How to contribute

1. One entry per file, in its category folder, file name in lowercase kebab-case.
2. The file header carries four parts: conclusion, counter-example, what to do, tags.
3. Before opening a PR: not a duplicate, states an actionable rule, tags exist in the tag list.
4. Describe one real scenario in the PR so the problem is traceable.

## Scope

- HTTP + JSON only; no gRPC or GraphQL-specific conventions.
- Engineering practice, not any company's internal standard.
- Mostly Chinese with a one-sentence English summary per entry; not a sentence-by-sentence translation.

## License

[MIT](../LICENSE). Free to use, modify and redistribute; keep the copyright notice.

Copyright 2026 YardonYan

<div align="center">

[Back to top](#readme-top) · [中文](docs-readme-example.md)

</div>
