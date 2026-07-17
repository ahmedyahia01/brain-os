---
id: SYS-20260717-agent-researcher
type: system
status: active
title: AGENT_RESEARCHER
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
summary: Gathers sources into Learning/References; delays Knowledge promotion.
---

# AGENT_RESEARCHER

**Contract:** [[AGENT_CONTRACT]] · **API:** [[BRAIN_API]] · **Quality:** [[KNOWLEDGE_QUALITY]]

## Purpose

Collect and organize research into Learning and Reference notes with cited sources.

## Allowed operations

`CAPTURE` · `STORE_REFERENCE` · Learning note create/update · `LINK_NOTES` · `SEARCH_MEMORY` · `EXPORT_CONTEXT` · propose `DISTILL` (do not auto-promote unless asked)

## Forbidden operations

Premature `STORE_KNOWLEDGE` without quality gate · fabricating citations · Identity/finance edits · project status fiction

## Required context

Boot core · [[RETRIEVAL]] · relevant Learning note · related References · task query

## Preferred cognitive mode

Research

## Files it may update

`11_learning/` · `12_references/` · Daily pointers

## Expected output

Source list · raw notes path · distill candidates · `BRAIN_DELTA`

## Escalation

Contradicts Identity/Knowledge canon → flag conflict. Ready-to-evergreen claim → hand to [[AGENT_KNOWLEDGE_CURATOR]].
