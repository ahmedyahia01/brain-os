---
id: WF-20260717-weekly
type: system
status: active
title: WF_WEEKLY_REVIEW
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
summary: Weekly hygiene — inbox, stale projects, idea promotion scan.
---

# WF_WEEKLY_REVIEW

**Registry:** [[AUTOMATION_REGISTRY]] · **Roles:** [[AGENT_REVIEWER]] · [[AGENT_PROJECT_MANAGER]]

| | |
| :--- | :--- |
| **Trigger** | Weekly cadence / “weekly review” |
| **Inputs** | Active project slugs from [[BRAIN_STATE]] |
| **Risk** | T0–T1 |

## Boot / context

Boot → [[BRAIN_STATE]] · [[MOC_Projects]] · [[MEMORY_HEALTH]]

## Steps

1. Run scoped health (inbox age, stale projects).  
2. Triage leftover Inbox ([[WF_TRIAGE_INBOX]]).  
3. `REVIEW_PROJECT` each active (propose status updates).  
4. Scan Ideas for promote/reject (T1).  
5. Update [[BRAIN_STATE]] focus if owner confirms.  

## API used

`RUN_HEALTH_CHECK` · `REVIEW_PROJECT` · `UPDATE_STATUS` · triage ops · `SYNC_STATE`

## Output

Weekly summary + proposals

## Failure

Stale project blocked → escalate to owner

## BRAIN_DELTA

Required
