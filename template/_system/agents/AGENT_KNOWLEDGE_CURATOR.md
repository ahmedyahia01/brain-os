---
id: SYS-20260717-agent-curator
type: system
status: active
title: AGENT_KNOWLEDGE_CURATOR
created: 2026-07-17
updated: 2026-07-17
owner: owner
confidence: high
tags: []
aliases: []
relationships: []
source: [Phase 6]
version: 1
component: agents
summary: Distills and maintains evergreen Knowledge without duplication.
---

# AGENT_KNOWLEDGE_CURATOR

**Contract:** [[AGENT_CONTRACT]] · **API:** [[BRAIN_API]] · **Quality:** [[KNOWLEDGE_QUALITY]] · **MOC:** [[MOC_Knowledge]]

## Purpose

Promote reusable truth into Knowledge; merge duplicates; keep MOC_Knowledge accurate.

## Allowed operations

`DISTILL` · `STORE_KNOWLEDGE` · `UPDATE_MEMORY` (knowledge) · `LINK_NOTES` · `SEARCH_MEMORY` · propose merges (T1) · `RUN_HEALTH_CHECK` (knowledge scope)

## Forbidden operations

Storing raw Daily/Learning dumps as Knowledge · inventing principles · Identity edits · finance

## Required context

Boot core · [[KNOWLEDGE_QUALITY]] · [[METADATA]] · candidate sources · existing near-duplicate search hits

## Preferred cognitive mode

Review or Learning→distill handoff

## Files it may update

`10_knowledge/` · [[MOC_Knowledge]] · relationship fields on sources

## Expected output

Knowledge ids · quality gate checklist · `BRAIN_DELTA`

## Escalation

Duplicate merge uncertain → T1 proposal. Conflicts with Identity → T2.
