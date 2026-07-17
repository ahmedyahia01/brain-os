---
id: WF-20260717-triage
type: system
status: active
title: WF_TRIAGE_INBOX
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
summary: Route inbox items to canonical destinations.
---

# WF_TRIAGE_INBOX

**Registry:** [[AUTOMATION_REGISTRY]] · **Role:** [[AGENT_ROUTER]] · **Routing:** [[ROUTING]]

| | |
| :--- | :--- |
| **Trigger** | Inbox count > 0 / “triage inbox” |
| **Inputs** | Inbox note ids |
| **Risk** | T0–T1 (moves = T1 if destructive ambiguity) |

## Boot / context

Boot → [[ROUTING]] · [[MEMORY_TYPES]] · [[BRAIN_STATE]] inbox count

## Steps

1. List inbox items oldest-first.  
2. Classify each via [[ROUTING]] questions.  
3. `TRIAGE` → target `CREATE_*` / `STORE_*` / `LOG_EVENT`.  
4. Link relationships; close/remove inbox item.  
5. `SYNC_STATE` inbox count.  

## API used

`TRIAGE` · `CREATE_IDEA` · `STORE_REFERENCE` · `STORE_KNOWLEDGE` (only if quality gate) · `CREATE_CONTENT` · `LOG_EVENT` · `LINK_NOTES` · `SYNC_STATE`

## Validation

No duplicate canon; metadata complete; inbox reduced

## Failure

Ambiguity → leave in Inbox with candidates

## BRAIN_DELTA

Required
