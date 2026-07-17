---
id: WF-20260717-monthly
type: system
status: active
title: WF_MONTHLY_REVIEW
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
summary: Monthly distill, dedupe, metrics definitions check.
---

# WF_MONTHLY_REVIEW

**Registry:** [[AUTOMATION_REGISTRY]] · **Roles:** [[AGENT_KNOWLEDGE_CURATOR]] · [[AGENT_HEALTH_MONITOR]]

| | |
| :--- | :--- |
| **Trigger** | Monthly / “monthly review” |
| **Inputs** | Distill queues; duplicate suspects |
| **Risk** | T1 (merges/archives) |

## Boot / context

Boot → [[MOC_Knowledge]] · [[KNOWLEDGE_QUALITY]] · [[MEMORY_HEALTH]]

## Steps

1. Full `RUN_HEALTH_CHECK`.  
2. Process distill queues ([[WF_DISTILL_KNOWLEDGE]]).  
3. Propose duplicate merges (T1).  
4. Confirm metrics definitions remain Unknown or verified — never invent.  
5. Archive inactive ideas with reason (T1).  

## API used

`RUN_HEALTH_CHECK` · `DISTILL` · `STORE_KNOWLEDGE` · `ARCHIVE_ITEM` · `SYNC_STATE`

## Output

Health score · distill report · pending T1 list

## Failure

Merge conflict → leave both + flag

## BRAIN_DELTA

Required
