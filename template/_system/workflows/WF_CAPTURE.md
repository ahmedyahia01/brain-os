---
id: WF-20260717-capture
type: system
status: active
title: WF_CAPTURE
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
summary: Capture raw information into Inbox or Daily.
---

# WF_CAPTURE

**Registry:** [[AUTOMATION_REGISTRY]] · **Role:** [[AGENT_ROUTER]] · **API:** [[BRAIN_API]]

| | |
| :--- | :--- |
| **Trigger** | Owner shares raw info / “capture this” |
| **Inputs** | Raw text; optional date |
| **Risk** | T0 |

## Boot / context

[[AGENT_CONTRACT]] boot → Thinking/Execution → [[ROUTING]] summary

## Steps

1. Classify quickly: today-event → Daily; else → Inbox.  
2. `CAPTURE` or `LOG_EVENT`.  
3. Apply [[METADATA]] via template fields.  
4. Link [[BRAIN_OS]] / relevant hub if known.  
5. Validate non-empty body + required frontmatter.  

## API used

`CAPTURE` · `LOG_EVENT` · `LINK_NOTES` · `SYNC_STATE` (inbox count)

## Output

Note path + id

## Failure

If unclassifiable → Inbox `#needs-triage`

## BRAIN_DELTA

Required per [[SESSION_PROTOCOL]]
