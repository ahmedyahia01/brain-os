---
id: WF-20260717-archive
type: system
status: active
title: WF_SAFE_ARCHIVE
created: 2026-07-17
updated: 2026-07-17
owner: owner
confidence: high
tags: []
aliases: []
relationships: []
source: [Phase 6]
version: 1
component: workflow
summary: Archive with reason; prefer over delete.
---

# WF_SAFE_ARCHIVE

**Registry:** [[AUTOMATION_REGISTRY]] · **Lifecycle:** [[LIFECYCLE]] · **Approvals:** [[APPROVAL_POLICY]]

| | |
| :--- | :--- |
| **Trigger** | “archive {id}” |
| **Inputs** | id, reason, successor? |
| **Risk** | T1 (default) |

## Boot / context

Boot → target note · links · [[BRAIN_STATE]] if active project

## Steps

1. Confirm reason present.  
2. Owner approval (T1).  
3. `ARCHIVE_ITEM` with metadata (`archived_at`, `archive_reason`, `prior_type`).  
4. Repair links / MOCs.  
5. Remove from actives via `SYNC_STATE`.  

## API used

`ARCHIVE_ITEM` · `LINK_NOTES` · `SYNC_STATE`

## Validation

Reason stored; not deleted; State updated

## Failure

No reason / no approval → abort

## BRAIN_DELTA

Required
