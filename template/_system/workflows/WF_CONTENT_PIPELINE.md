---
id: WF-20260717-content
type: system
status: active
title: WF_CONTENT_PIPELINE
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
summary: Idea → draft → brand check → publish gate.
---

# WF_CONTENT_PIPELINE

**Registry:** [[AUTOMATION_REGISTRY]] · **Role:** [[AGENT_CONTENT_CREATOR]] · **Brand:** [[BRAND]]

| | |
| :--- | :--- |
| **Trigger** | “create content” / script or module request |
| **Inputs** | platform, topic, stage target |
| **Risk** | T0 drafts; publish claim = owner confirm |

## Boot / context

Boot → [[BRAND]] · [[GOALS]] · [[MOC_Content]] · related Knowledge

## Steps

1. Select hub (YouTube/Facebook/Course Modules/Scripts/Hooks).  
2. `CREATE_CONTENT` with [[TPL_Content]].  
3. Brand check against [[BRAND]].  
4. Link `teaches` Knowledge if educational.  
5. Publish stage only with owner confirmation.  

## API used

`CREATE_CONTENT` · `UPDATE_MEMORY` · `LINK_NOTES` · `LOG_EVENT`

## Validation

Brand rules respected; no fake metrics/catalog

## Failure

Missing brand fit → revise before save as ready

## BRAIN_DELTA

Required
