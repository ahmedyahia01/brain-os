---
id: SYS-20260717-session-protocol
type: system
status: active
title: SESSION_PROTOCOL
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
summary: Mandatory session lifecycle and BRAIN_DELTA report.
---

# SESSION_PROTOCOL

**Contract:** [[AGENT_CONTRACT]] · **OS:** [[BRAIN_OS]] · **State:** [[BRAIN_STATE]] · **Handoff:** [[CROSS_AI_HANDOFF]]

---

## Lifecycle

```
SESSION_START
  → Boot ([[AGENT_CONTRACT]])
  → BRAIN_READY
  → TASK_PLAN
  → API_OPERATIONS          # Brain API only
  → VALIDATION
  → BRAIN_DELTA
  → SESSION_END
```

### SESSION_START
Owner message received. Do not write before BRAIN_READY.

### BRAIN_READY
Emit short readiness: `os_version`, `mode`, `identity: loaded`, `active_projects`, `health`, `safe_mode`, `constraints`.

### TASK_PLAN
State intended API ops + approval tier + files in scope.

### API_OPERATIONS
Execute only [[BRAIN_API]] operations; respect [[APPROVAL_POLICY]].

### VALIDATION
Check: no orphans created, metadata present, links resolve, no fabricated facts, State coherent.

### BRAIN_DELTA
Mandatory end report (below).

### SESSION_END
Stop. Do not auto-start next phase/workflow unless asked.

---

## Mandatory end report

```
BRAIN_DELTA:
- created:
- updated:
- moved:
- archived:
- deleted:
- links_added:
- canonical_truth_changed:
- state_changed:
- unresolved:
- recommended_next_action:
```

Use `none` for empty fields. `canonical_truth_changed: yes` requires listing which canon notes changed.
