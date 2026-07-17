---
id: WF-20260717-project-review
type: system
status: active
title: WF_PROJECT_REVIEW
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
summary: Deep review of one project hub.
---

# WF_PROJECT_REVIEW

**Registry:** [[AUTOMATION_REGISTRY]] · **Role:** [[AGENT_PROJECT_MANAGER]]

| | |
| :--- | :--- |
| **Trigger** | “review project {slug}” |
| **Inputs** | `slug` |
| **Risk** | T0–T1 |

## Boot / context

Boot → project hub · status · roadmap · related Knowledge/Refs

## Steps

1. `REVIEW_PROJECT`.  
2. Diff roadmap vs status; list blockers.  
3. Propose `UPDATE_STATUS` / `PLAN_PROJECT` changes.  
4. Capture Decisions if choices made.  
5. Sync [[MOC_Projects]] / [[BRAIN_STATE]] if needed.  

## API used

`REVIEW_PROJECT` · `UPDATE_STATUS` · `PLAN_PROJECT` · `CREATE_DECISION` · `LOG_EVENT` · `SYNC_STATE`

## Validation

No invented completions; links valid

## Failure

Missing project hub → stop; report structural defect

## BRAIN_DELTA

Required
