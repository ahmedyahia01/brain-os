---
id: WF-20260717-daily
type: system
status: active
title: WF_DAILY_REVIEW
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
summary: Close the day — open loops, distill candidates, state sync.
---

# WF_DAILY_REVIEW

**Registry:** [[AUTOMATION_REGISTRY]] · **Template:** [[TPL_Daily]]

| | |
| :--- | :--- |
| **Trigger** | End of day / “daily review” |
| **Inputs** | Today’s date; optional focus |
| **Risk** | T0 |

## Boot / context

Boot → [[GOALS]] · [[BRAIN_STATE]] · today’s Daily · Inbox count

## Steps

1. Ensure `02_daily/YYYY-MM-DD.md` exists.  
2. Review open loops; mark done/carry.  
3. List distill candidates (do not auto-STORE_KNOWLEDGE).  
4. Note project status touches via `LOG_EVENT` only.  
5. Light `SYNC_STATE`.  

## API used

`LOG_EVENT` · `SEARCH_MEMORY` · `SYNC_STATE`

## Output

Updated Daily + carry list

## Failure

Missing Daily → create via [[TPL_Daily]]

## BRAIN_DELTA

Required
