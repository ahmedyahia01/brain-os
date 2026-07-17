---
id: SYS-20260717-inbox-readme
type: system
status: active
title: Inbox README
created: 2026-07-17
updated: 2026-07-17
owner: owner
confidence: high
tags: []
aliases: []
relationships: []
source: [Phase 7]
version: 1
component: daily-os
summary: Inbox operating system rules.
---

# Inbox Operating System — README

**OS:** [[BRAIN_OS]] · **Home:** [[MOC_Home]] · **Routing:** [[ROUTING]] · **API:** [[BRAIN_API]] · **WF:** [[WF_CAPTURE]] · [[WF_TRIAGE_INBOX]] · **Template:** [[TPL_QuickCapture]]

## Capture rules

1. Unsorted input → `01_inbox/` (or Daily if clearly “today’s event”).  
2. Use [[TPL_QuickCapture]] when type is known.  
3. Never invent Identity/finance while capturing.  
4. One capture ≈ one note when possible.

## Processing rules

1. Oldest first.  
2. Classify with [[ROUTING]] decision questions.  
3. Write to canonical home via Brain API.  
4. Link; do not duplicate.  
5. Remove/close inbox item after successful triage.

## Maximum Inbox age

- Target: process within **7 days** ([[MEMORY_HEALTH]]).  
- Overflow alert: count > 20 or oldest > 7d → prioritize [[WF_TRIAGE_INBOX]].

## Routing examples

| Capture | Destination |
| :--- | :--- |
| Fleeting idea | `21_ideas/active/` |
| Tool fact | `12_references/...` |
| Today’s event | `02_daily/YYYY-MM-DD.md` |
| Reusable principle | Knowledge (after quality gate) |
| Script draft | `23_content/...` |
| Unclear | stay Inbox `#needs-triage` |

## Triage workflow

Follow [[WF_TRIAGE_INBOX]] · Role: [[AGENT_ROUTER]]

## API operations

`CAPTURE` · `TRIAGE` · `LOG_EVENT` · `CREATE_IDEA` · `STORE_REFERENCE` · `CREATE_CONTENT` · `LINK_NOTES` · `SYNC_STATE`
