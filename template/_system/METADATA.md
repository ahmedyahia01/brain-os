# METADATA

Universal metadata specification v1.0.0. Part of [[MEMORY_ENGINE]].

**See also:** [[MEMORY_TYPES]] · [[RELATIONSHIPS]] · [[TPL_Knowledge]] · [[BRAIN_API]] · [[MEMORY_HEALTH]]

---

## Required fields (all note types)

```yaml
---
id: string                 # stable unique id (recommended UUID or TYPE-YYYYMMDD-slug)
type: identity|knowledge|reference|project|idea|learning|business|content|decision|daily|archive|system|meeting|inbox
status: inbox|active|incubating|blocked|done|evergreen|reference|archived|rejected|draft|published
title: string
created: YYYY-MM-DD
updated: YYYY-MM-DD
owner: string              # default owner
confidence: high|medium|low
tags: []
aliases: []
relationships: []          # list of { target, relation } using [[RELATIONSHIPS]]
source: []                 # urls, people, notes, or "first-hand"
version: semver-or-int     # note-local version, start at 1
---
```

## Optional fields (universal)

| Field | Purpose |
| :--- | :--- |
| `verified` | `true\|false` — tested or confirmed |
| `verified_at` | date |
| `expires` | for temporary notes |
| `language` | `en\|ar\|mixed` |
| `ai_touch` | last edited with AI help |
| `pinned` | mirror of pin intent (STATE is source for session pins) |
| `privacy` | `public\|private\|restricted` |
| `summary` | one-line retrieval hint |

## Type-specific fields

| Type | Extra required / strongly expected |
| :--- | :--- |
| **Identity** | (file role implied by filename; avoid duplicate bios) |
| **Knowledge** | `domain`, `reusability: high` |
| **Reference** | `entity_kind: person\|tool\|hardware\|vendor\|link\|checklist` |
| **Project** | `slug`, `stage: discovery\|build\|ship\|maintain` |
| **Idea** | `energy?`, `next_review?` |
| **Learning** | `format: course\|book\|tutorial\|raw`, `progress` |
| **Business** | `venture?`, `area: finance\|operations\|metrics\|clients\|offers\|venture` |
| **Content** | `platform`, `stage: idea\|draft\|edit\|published` |
| **Decision** | `decision`, `rationale`, `consequences`, `scope`, `reversible` |
| **Daily** | `date` (must match filename) |
| **Meeting** | `meeting_date`, `participants[]` |
| **Archive** | `archived_at`, `archive_reason`, `prior_type`, `successor?` |
| **System** | `component` (engine\|template\|api\|routing\|…) |
| **Inbox** | `triage_candidates[]?` |

## Status vocabulary

`inbox` · `active` · `incubating` · `blocked` · `done` · `evergreen` · `reference` · `archived` · `rejected` · `draft` · `published`

## Validation

Missing required fields = health failure ([[MEMORY_HEALTH]]). AIs must fill required fields on every `CREATE_*` / `STORE_*`.
