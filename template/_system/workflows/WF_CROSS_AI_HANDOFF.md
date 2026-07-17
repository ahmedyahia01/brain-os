---
id: WF-20260717-handoff
type: system
status: active
title: WF_CROSS_AI_HANDOFF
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
summary: Build and consume Context Packs between AIs.
---

# WF_CROSS_AI_HANDOFF

**Registry:** [[AUTOMATION_REGISTRY]] · **Spec:** [[CROSS_AI_HANDOFF]] · **Session:** [[SESSION_PROTOCOL]]

| | |
| :--- | :--- |
| **Trigger** | Switch AI host / “export context for …” |
| **Inputs** | task, mode, write scope |
| **Risk** | T0 |

## Boot / context

Boot → `EXPORT_CONTEXT` inputs · [[BRAIN_STATE]] snapshot

## Steps

1. Select mode + approval ceiling.  
2. Build Context Pack ([[CROSS_AI_HANDOFF]]).  
3. Hand pack to receiver.  
4. Receiver boots and loads only listed notes.  
5. Receiver returns `BRAIN_DELTA`.  

## API used

`EXPORT_CONTEXT` · `SEARCH_MEMORY` · (receiver) scoped write APIs

## Validation

Pack complete; no vault dump; secrets omitted

## Failure

Incomplete pack → do not hand off

## BRAIN_DELTA

Required from both sender (pack created) and receiver (work done)
