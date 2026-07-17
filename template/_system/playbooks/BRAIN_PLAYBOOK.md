---
id: SYS-20260717-playbook
type: system
status: active
title: BRAIN_PLAYBOOK
created: 2026-07-17
updated: 2026-07-17
owner: owner
confidence: high
tags: []
aliases: []
relationships: []
source: [Phase 7]
version: 1
component: playbook
summary: Daily operating playbook for humans and AIs.
---

# BRAIN_PLAYBOOK

Practical operating procedures. Constitution remains [[BRAIN_OS]].

**Home:** [[MOC_Home]] · **Manual:** [[README]] · **Contract:** [[AGENT_CONTRACT]] · **API:** [[BRAIN_API]] · **Modes:** [[COGNITIVE_MODES]] · **Reviews:** [[REVIEWS]]

---

## Morning startup

1. AI: Boot per [[AGENT_CONTRACT]]. Human: open [[MOC_Home]].  
2. Check [[BRAIN_STATE]] (focus, health, inbox, actives).  
3. Open today’s Daily ([[MOC_Daily]]).  
4. Skim Inbox ([[Inbox README]]).  
5. Choose mode + one project block.

## Starting a project

1. Confirm commitment (not a vague idea).  
2. `CREATE_PROJECT` / [[TPL_Project]] under `20_projects/{slug}/`.  
3. Link [[MOC_Projects]] · update [[BRAIN_STATE]] actives.  
4. Optional: `PROMOTE_IDEA` if from Ideas.

## Capturing knowledge

1. Prefer Learning/Daily first.  
2. When reusable → [[WF_DISTILL_KNOWLEDGE]] + [[KNOWLEDGE_QUALITY]].  
3. `STORE_KNOWLEDGE` with [[TPL_Knowledge]]; link [[MOC_Knowledge]].

## Creating content

1. Mode: Teaching (educational) or Creative/Writing.  
2. Load [[BRAND]].  
3. [[WF_CONTENT_PIPELINE]] · hubs on [[MOC_Content]].  
4. Publish only with owner confirmation.

## Learning workflow

1. Register/open track on [[MOC_Learning]].  
2. Raw notes in `11_learning/`.  
3. Queue distill; do not premature-promote.

## Research workflow

1. Role: [[AGENT_RESEARCHER]] · Mode: Research.  
2. Sources → References/Learning.  
3. Hand distill candidates to curator.

## Ending the day

1. [[WF_DAILY_REVIEW]].  
2. Carry open loops.  
3. `BRAIN_DELTA` if AI session wrote anything ([[SESSION_PROTOCOL]]).

## Weekly cleanup

Run [[WF_WEEKLY_REVIEW]] · update project statuses · triage Inbox.

## Monthly cleanup

Run [[WF_MONTHLY_REVIEW]] · distill · dedupe proposals · archive stale ideas (T1).

## Cross-AI collaboration

1. [[WF_CROSS_AI_HANDOFF]] · [[CROSS_AI_HANDOFF]] Context Pack.  
2. Receiver boots Kernel; limited write scope.  
3. Return `BRAIN_DELTA`.
