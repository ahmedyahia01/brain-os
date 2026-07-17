---
id: WF-20260717-health
type: system
status: active
title: WF_BRAIN_HEALTH_CHECK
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
summary: Run health checks and apply T0 repairs.
---

# WF_BRAIN_HEALTH_CHECK

**Registry:** [[AUTOMATION_REGISTRY]] · **Role:** [[AGENT_HEALTH_MONITOR]] · **Health:** [[MEMORY_HEALTH]]

| | |
| :--- | :--- |
| **Trigger** | “health check” / weekly review step |
| **Inputs** | optional scope |
| **Risk** | T0 auto; T1+ propose |

## Boot / context

Boot → [[MEMORY_HEALTH]] · [[APPROVAL_POLICY]] · [[BRAIN_STATE]]

## Steps

1. `RUN_HEALTH_CHECK`.  
2. Apply T0 repairs only.  
3. List T1/T2 proposals.  
4. Write score to [[BRAIN_STATE]].  
5. `SYNC_STATE`.  

## API used

`RUN_HEALTH_CHECK` · `SYNC_STATE` · T0 `UPDATE_MEMORY` metadata

## Validation

Score recorded; proposals not silently applied if T1+

## Failure

Kernel/State mismatch → Safe Mode recommendation

## BRAIN_DELTA

Required
