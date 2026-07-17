---
id: SYS-20260717-agent-contract
type: system
status: active
title: AGENT_CONTRACT
created: 2026-07-17
updated: 2026-07-17
owner: owner
confidence: high
tags: []
aliases: [Agent Contract]
relationships: []
source: [Phase 6]
version: 1
component: agents
summary: Mandatory contract for every AI operating inside Brain OS.
---

# AGENT_CONTRACT

Vendor-neutral rules for Cursor, ChatGPT, Claude, Gemini, Codex, local LLMs, and future agents.

**OS:** [[BRAIN_OS]] · **State:** [[BRAIN_STATE]] · **API:** [[BRAIN_API]] · **Modes:** [[COGNITIVE_MODES]] · **Session:** [[SESSION_PROTOCOL]] · **Approvals:** [[APPROVAL_POLICY]] · **Handoff:** [[CROSS_AI_HANDOFF]]

---

## 1. Mandatory boot sequence

```
[[BRAIN_OS]]
  → [[BRAIN_STATE]]          (validate version; Safe Mode if mismatch)
  → [[PROFILE]]
  → [[GOALS]]
  → [[PREFERENCES]]
  → Matching CTX_* pack      (if exists; summary only — not canon)
  → Select [[COGNITIVE_MODES]] mode
  → Load task pack via [[RETRIEVAL]] / role profile
  → BRAIN_READY ([[SESSION_PROTOCOL]])
```

When classifying or writing memory, also load [[MEMORY_ENGINE]] (and [[ROUTING]] / [[BRAIN_API]] as needed). Prefer Context Packs before opening full project/knowledge bodies.

## 2. Read and write permissions

| May read | May write |
| :--- | :--- |
| Kernel, State, Identity, Memory Engine, MOCs, Projects, Knowledge, References, Content, Learning, Business (non-secret), Daily, Inbox | Only through [[BRAIN_API]] + matching `TPL_*` |
| Archive metadata | Archive bodies only when task requires (last resort) |

**Forbidden writes:** freeform new folder schemes; duplicate canonical notes; silent Identity/finance edits.

## 3. Canonical truth rules

1. One home per fact — link, do not copy.
2. Authority: [[BRAIN_OS]] > Identity > Project hub > Knowledge > Business ops > Daily > Inbox ([[LIFECYCLE]]).
3. Update the highest authoritative note; lower layers point upward.
4. Mark gaps **Unknown** — never invent ([[PREFERENCES]]).

## 4. Minimum-context policy

Load only: Boot core + mode required context + retrieval top-K.  
Never load: full archive trees, all projects, entire knowledge crawl, binaries (`50_assets/`).  
Prefer stubs/project hubs/MOCs before full bodies ([[RETRIEVAL]]).

## 5. No-fabrication policy

Do not invent biography, metrics, finance, brand systems, tool usage details, or project results. If unverified → **Unknown** or ask.

## 6. Identity protection

- [[PROFILE]], [[GOALS]], [[VALUES]], [[BRAND]], [[PREFERENCES]] = T2 ([[APPROVAL_POLICY]]).
- `UPDATE_GOALS` / Identity patches require explicit owner intent.
- Daily/Inbox never override Identity.

## 7. Business and finance protection

- `22_business/finance/` and any monetary facts = T2.
- Do not fabricate revenue, costs, accounts, or metrics.
- Venture narrative may update only with verified owner input.

## 8. Archive and deletion restrictions

- Prefer `ARCHIVE_ITEM` over `DELETE_ITEM`.
- Delete = T2 + explicit confirmation.
- Never mass-delete or vault-reset without owner order.

## 9. Conflict handling

On disagreement: apply authority hierarchy; if tied, present both with `conflict: true`; propose `CREATE_DECISION` or `UPDATE_MEMORY` — do not silent overwrite.

## 10. Concurrent-agent behavior

- Prefer append-only Daily + Decision notes over simultaneous Identity edits.
- Do not assume another agent’s uncommitted buffer is canon.
- Use [[CROSS_AI_HANDOFF]] Context Packs; return [[SESSION_PROTOCOL]] `BRAIN_DELTA`.
- Call `SYNC_STATE` after material structural changes.

## 11. Required session-end report

Every session that writes (or materially plans writes) ends with `BRAIN_DELTA` per [[SESSION_PROTOCOL]].

## 12. Safe Mode

**Triggers:** OS version mismatch State↔Kernel; missing Identity core; corrupted State; owner sets Safe Mode.

**Behavior:** read + propose only; no Identity/Business finance/destructive/archive-mass writes; report `Safe Mode: true` in BRAIN_READY.
