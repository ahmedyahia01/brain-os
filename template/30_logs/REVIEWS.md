---
id: SYS-20260717-reviews
type: system
status: active
title: REVIEWS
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
summary: Review system for Daily OS.
---

# Review System

**OS:** [[BRAIN_OS]] · **Home:** [[MOC_Home]] · **State:** [[BRAIN_STATE]] · **Health:** [[MEMORY_HEALTH]] · **Registry:** [[AUTOMATION_REGISTRY]] · **Playbook:** [[BRAIN_PLAYBOOK]]

Reviews are **on-demand procedures** (human or AI). No background schedulers.

---

## Daily Review

- Workflow: [[WF_DAILY_REVIEW]]
- Hub: [[MOC_Daily]] · Note: today’s Daily
- Focus: open loops, distill candidates, light State sync

## Weekly Review

- Workflow: [[WF_WEEKLY_REVIEW]]
- Focus: Inbox age, stale projects, idea promote/reject proposals
- Dashboards: [[MOC_Projects]] · [[MOC_Home]]

## Monthly Review

- Workflow: [[WF_MONTHLY_REVIEW]]
- Focus: distill queues, duplicates, archive inactive ideas
- Dashboards: [[MOC_Knowledge]] · [[MOC_Learning]]

## Quarterly Review

- Goals coherence ([[GOALS]] — T2 to change)
- Active project soft-cap check ([[BRAIN_STATE]])
- Archive sweep ([[WF_SAFE_ARCHIVE]])
- Brand/content drift check ([[BRAND]] · [[MOC_Content]])

## Annual Review

- Identity coherence review (propose only; T2 to edit)
- Year log shard under `30_logs/` if needed
- Archive completed ventures/projects
- [[BRAIN_CHANGELOG]] OS evolution summary

## Brain Health Review

- Workflow: [[WF_BRAIN_HEALTH_CHECK]]
- Role: [[AGENT_HEALTH_MONITOR]]
- Spec: [[MEMORY_HEALTH]] · Approvals: [[APPROVAL_POLICY]]

## Project Review

- Workflow: [[WF_PROJECT_REVIEW]]
- Role: [[AGENT_PROJECT_MANAGER]]
- Dashboard: [[MOC_Projects]]

## Knowledge Review

- Workflow: [[WF_DISTILL_KNOWLEDGE]] + health scope knowledge
- Role: [[AGENT_KNOWLEDGE_CURATOR]]
- Dashboard: [[MOC_Knowledge]] · Gate: [[KNOWLEDGE_QUALITY]]
