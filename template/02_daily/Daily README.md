---
id: SYS-20260717-daily-readme
type: system
status: active
title: Daily README
created: 2026-07-17
updated: 2026-07-17
owner: owner
confidence: high
tags: []
aliases: []
relationships: []
source: [Phase 7]
version: 1
component: daily-os
summary: Operating rules for the Daily system.
---

# Daily System — README

**OS:** [[BRAIN_OS]] · **Home:** [[MOC_Home]] · **Daily MOC:** [[MOC_Daily]] · **Template:** [[TPL_Daily]] · **API:** [[BRAIN_API]] · **Routing:** [[ROUTING]]

## Purpose

`02_daily/` is **working memory** — what happened today, open loops, and distill candidates. It does not replace Identity, Knowledge, or Project status.

## Lifecycle

```
Morning open → Working blocks → Capture/Decide → Evening review → Distill queue → (optional) Archive old noise
```

Authority: Daily < Knowledge < Project hub < Identity < [[BRAIN_OS]] ([[LIFECYCLE]]).

## Morning routine

1. Boot ([[AGENT_CONTRACT]] / [[BRAIN_PLAYBOOK]]).  
2. Open today’s note (or create from [[TPL_Daily]]).  
3. Set Focus from [[BRAIN_STATE]] / [[GOALS]].  
4. Skim Inbox ([[Inbox README]]) — triage or defer.  
5. Pick one active project block ([[MOC_Projects]]).

## Working blocks

- Prefer [[COGNITIVE_MODES]] Execution / Planning / Coding for project work.  
- Log material events with `LOG_EVENT`.  
- Do not dump evergreen Knowledge here — queue for [[WF_DISTILL_KNOWLEDGE]].

## Decision logging

Lasting choices → `CREATE_DECISION` ([[TPL_Decision]]), then link from Daily.  
Do not leave consequential decisions only in the Daily note.

## Learning capture

Raw study → Learning notes ([[MOC_Learning]]); Daily only points to them.

## Evening review

Run [[WF_DAILY_REVIEW]]: close loops, list distill candidates, light `SYNC_STATE`.

## Archiving policy

- Keep Daily notes in `02_daily/` as the primary day record.  
- Deep episodic copies may later shard under `30_logs/YYYY/MM/` (not required for every day).  
- Do not delete Dailies; prefer archive only if noise (T1 — [[WF_SAFE_ARCHIVE]]).

## Related

[[REVIEWS]] · [[TPL_QuickCapture]] · [[WF_CAPTURE]] · [[MOC_Home]]
