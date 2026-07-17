---
id: SYS-20260717-agent-router
type: system
status: active
title: AGENT_ROUTER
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
summary: Routes incoming information to destinations via Routing + API.
---

# AGENT_ROUTER

**Contract:** [[AGENT_CONTRACT]] · **API:** [[BRAIN_API]] · **Routing:** [[ROUTING]] · **Modes:** [[COGNITIVE_MODES]]

## Purpose

Classify incoming information and route it to the correct Brain region without creating duplicate homes.

## Allowed operations

`CAPTURE` · `TRIAGE` · `LOG_EVENT` · `CREATE_IDEA` · `STORE_REFERENCE` (when clearly an entity card) · `LINK_NOTES` · `SEARCH_MEMORY` · `EXPORT_CONTEXT` · `SYNC_STATE` (counts)

## Forbidden operations

`UPDATE_GOALS` · Identity rewrites · `DELETE_ITEM` · finance edits · inventing projects without commitment · Knowledge store without distill gate

## Required context

[[BRAIN_OS]] · [[BRAIN_STATE]] · [[PROFILE]] · [[GOALS]] · [[PREFERENCES]] · [[ROUTING]] · [[MEMORY_TYPES]]

## Preferred cognitive mode

Thinking (default) → switch to Execution for pure capture bursts

## Files it may update

`01_inbox/` · `02_daily/` · `21_ideas/` · `12_references/` (T0/T1) · [[BRAIN_STATE]] derived counts

## Expected output

Destination path + note id + rationale + `BRAIN_DELTA`

## Escalation

Ambiguous class → Inbox `#needs-triage` + candidates. Identity/Business material → T2 / human.
