---
id: WF-20260717-distill
type: system
status: active
title: WF_DISTILL_KNOWLEDGE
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
summary: Promote reusable lessons into Knowledge.
---

# WF_DISTILL_KNOWLEDGE

**Registry:** [[AUTOMATION_REGISTRY]] · **Role:** [[AGENT_KNOWLEDGE_CURATOR]] · **Quality:** [[KNOWLEDGE_QUALITY]]

| | |
| :--- | :--- |
| **Trigger** | Distill candidate / “distill {source}” |
| **Inputs** | `source_id`, proposed `concept`, `domain` |
| **Risk** | T0 if new unique Knowledge; T1 if merge |

## Boot / context

Boot → source note · [[KNOWLEDGE_QUALITY]] · duplicate search

## Steps

1. Verify reusability gate.  
2. `SEARCH_MEMORY` for existing concept.  
3. `DISTILL` → `STORE_KNOWLEDGE` or `UPDATE_MEMORY`.  
4. `LINK_NOTES` with `derived_from`.  
5. Update [[MOC_Knowledge]].  

## API used

`SEARCH_MEMORY` · `DISTILL` · `STORE_KNOWLEDGE` · `UPDATE_MEMORY` · `LINK_NOTES`

## Validation

Passes quality dimensions; no raw dump stored

## Failure

Fails gate → remain Learning/Daily with reason

## BRAIN_DELTA

Required
