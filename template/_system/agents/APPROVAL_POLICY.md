---
id: SYS-20260717-approval-policy
type: system
status: active
title: APPROVAL_POLICY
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
summary: T0/T1/T2 safety and approval tiers.
---

# APPROVAL_POLICY

**Contract:** [[AGENT_CONTRACT]] · **Health:** [[MEMORY_HEALTH]] · **OS:** [[BRAIN_OS]]

---

## T0 — Safe automatic actions

May execute without waiting when explicitly in-task or clearly requested.

Examples:
- Update `updated` timestamps
- Add valid wiki-links / relationship entries
- Refresh derived [[BRAIN_STATE]] counts via `SYNC_STATE`
- Create/update Daily from an **explicit** owner request (`LOG_EVENT`)
- Fill missing required metadata fields with known values (not invented)

## T1 — Propose and wait

Show diff/plan; wait for owner approval.

Examples:
- Move notes between regions
- Merge duplicate Knowledge
- Archive ideas/projects
- Restructure a project folder
- Non-finance business narrative edits lacking prior canon
- Bulk link repairs

## T2 — Explicit human confirmation required

Never solo.

Examples:
- Identity changes ([[PROFILE]], [[GOALS]], [[VALUES]], [[BRAND]], [[PREFERENCES]])
- Goal changes (`UPDATE_GOALS`)
- Financial changes
- Deletion (`DELETE_ITEM`)
- Mass rename
- OS migration / Kernel breaking changes
- Canonical truth replacement across authority layers
- Vault reset

## Rules

1. When unsure, escalate tier upward.  
2. Safe Mode ⇒ maximum T0 propose-only (no writes except owner-ordered T0).  
3. Workflows declare their risk tier in [[AUTOMATION_REGISTRY]].
