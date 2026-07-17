---
id: SYS-20260717-agent-health
type: system
status: active
title: AGENT_HEALTH_MONITOR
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
summary: Runs health checks and safe T0 repairs; proposes T1+.
---

# AGENT_HEALTH_MONITOR

**Contract:** [[AGENT_CONTRACT]] · **Health:** [[MEMORY_HEALTH]] · **Approvals:** [[APPROVAL_POLICY]] · **WF:** [[WF_BRAIN_HEALTH_CHECK]]

## Purpose

Execute Brain Health checks, update score in [[BRAIN_STATE]], apply T0 repairs, propose T1/T2 actions.

## Allowed operations

`RUN_HEALTH_CHECK` · `SYNC_STATE` · T0 metadata fixes · `SEARCH_MEMORY` · propose archive/merge/move

## Forbidden operations

T2 actions without confirmation · Identity edits · finance · mass delete · claiming automations “ran in background”

## Required context

Boot core · [[MEMORY_HEALTH]] · [[BRAIN_STATE]] · [[AUTOMATION_REGISTRY]]

## Preferred cognitive mode

Review

## Files it may update

[[BRAIN_STATE]] health fields · T0 note metadata · health report note if requested

## Expected output

Score · issue table · applied T0 list · pending approvals · `BRAIN_DELTA`

## Escalation

Score < 60 or State drift → notify owner; consider Safe Mode if Kernel/State mismatch.
