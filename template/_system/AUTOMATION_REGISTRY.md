---
id: SYS-20260717-automation-registry
type: system
status: active
title: AUTOMATION_REGISTRY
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
summary: Registry of Brain OS workflows (manual AI/human procedures).
---

# AUTOMATION_REGISTRY

Executable operating procedures — **not** background daemons.

**OS:** [[BRAIN_OS]] · **Contract:** [[AGENT_CONTRACT]] · **Approvals:** [[APPROVAL_POLICY]] · **Modes:** [[COGNITIVE_MODES]]

Status vocabulary: `draft` · `validated` · `active` · `paused` · `deprecated`

A workflow is `active` only when fully defined and validated (Phase 6).

---

| id | name | trigger | mode | risk | inputs | outputs | approval | status |
| :--- | :--- | :--- | :--- | :--- | :--- | :--- | :--- | :--- |
| WF_CAPTURE | [[WF_CAPTURE]] | on demand | Thinking/Execution | T0 | raw text | inbox/daily note | none | active |
| WF_TRIAGE_INBOX | [[WF_TRIAGE_INBOX]] | on demand / weekly | Thinking | T0–T1 | inbox ids | routed notes | T1 if ambiguous move | active |
| WF_DAILY_REVIEW | [[WF_DAILY_REVIEW]] | daily | Reflection/Execution | T0 | date | daily updated | none | active |
| WF_WEEKLY_REVIEW | [[WF_WEEKLY_REVIEW]] | weekly | Review | T0–T1 | actives | summary + proposals | T1 proposals | active |
| WF_MONTHLY_REVIEW | [[WF_MONTHLY_REVIEW]] | monthly | Review | T1 | distill queues | health + merges | T1 merges/archives | active |
| WF_PROJECT_REVIEW | [[WF_PROJECT_REVIEW]] | on demand | Planning/Review | T0–T1 | slug | status/roadmap | T1 structural | active |
| WF_DISTILL_KNOWLEDGE | [[WF_DISTILL_KNOWLEDGE]] | on demand | Review/Learning | T0–T1 | source, concept | knowledge note | T1 merge | active |
| WF_CONTENT_PIPELINE | [[WF_CONTENT_PIPELINE]] | on demand | Teaching/Writing | T0 | platform, topic | content draft | publish confirm | active |
| WF_CROSS_AI_HANDOFF | [[WF_CROSS_AI_HANDOFF]] | host switch | any | T0 | task, mode, scope | Context Pack + delta | scope ceiling | active |
| WF_BRAIN_HEALTH_CHECK | [[WF_BRAIN_HEALTH_CHECK]] | on demand / weekly | Review | T0–T2 | scope? | score + issues | T1+ repairs | active |
| WF_SAFE_ARCHIVE | [[WF_SAFE_ARCHIVE]] | on demand | Review | T1 | id, reason | archived item | T1 required | active |

## Agent roles (logical)

[[AGENT_ROUTER]] · [[AGENT_RESEARCHER]] · [[AGENT_PROJECT_MANAGER]] · [[AGENT_KNOWLEDGE_CURATOR]] · [[AGENT_CONTENT_CREATOR]] · [[AGENT_REVIEWER]] · [[AGENT_HEALTH_MONITOR]]
