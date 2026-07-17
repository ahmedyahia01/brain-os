---
id: SYS-20260717-cross-ai-handoff
type: system
status: active
title: CROSS_AI_HANDOFF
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
summary: Vendor-neutral Context Pack for AI-to-AI handoff.
---

# CROSS_AI_HANDOFF

**Contract:** [[AGENT_CONTRACT]] · **Session:** [[SESSION_PROTOCOL]] · **API:** [[BRAIN_API]] · **Export:** `EXPORT_CONTEXT`

Receiving AI must **not** need the entire vault.

---

## Context Pack format

```yaml
context_pack:
  version: "1.0"
  task: ""
  cognitive_mode: ""          # from COGNITIVE_MODES
  owner_intent: ""
  constraints: []
  canonical_notes_loaded: []  # paths / titles only
  relevant_facts: []          # short bullets; cite note titles
  assumptions: []
  unresolved_questions: []
  allowed_write_scope: []     # folders or note ids
  approval_tier_ceiling: "T0|T1|T2"
  latest_brain_state:
    os_version: ""
    phase: ""
    health_score: ""
    active_projects: []
    current_focus: ""
    safe_mode: false
  expected_result: ""
  return_delta_format: "BRAIN_DELTA"  # SESSION_PROTOCOL
```

## Rules

1. Prefer `EXPORT_CONTEXT` to build the pack.  
2. Receiver boots [[BRAIN_OS]] → validates State → loads only listed canonical notes.  
3. Must not expand write scope beyond pack without owner.  
4. Must return `BRAIN_DELTA` to sender/owner.  
5. Secrets/finance omitted unless explicitly included and T2-approved.
