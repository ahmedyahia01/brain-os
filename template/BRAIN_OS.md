# Brain OS

**Version:** 1.1.0  
**Type:** Kernel / Master Brain Controller  
**Owner:** See [[PROFILE]] (`{{DISPLAY_NAME}}`)

**Runtime:** [[BRAIN_STATE]] · **History:** [[BRAIN_CHANGELOG]]  
**Identity:** [[PROFILE]] · [[GOALS]] · [[VALUES]] · [[BRAND]] · [[PREFERENCES]]  
**Memory Engine:** [[MEMORY_ENGINE]] · [[ROUTING]] · [[BRAIN_API]] · [[RETRIEVAL]] · [[METADATA]] · [[RELATIONSHIPS]]  
**Maps:** [[MOC_Home]] · [[MOC_Daily]] · [[MOC_Projects]] · [[MOC_Knowledge]] · [[MOC_Content]] · [[MOC_Business]] · [[MOC_Learning]]  
**Agents:** [[AGENT_CONTRACT]] · [[COGNITIVE_MODES]] · [[SESSION_PROTOCOL]] · [[APPROVAL_POLICY]] · [[AUTOMATION_REGISTRY]]  
**Daily OS:** [[README]] · [[BRAIN_PLAYBOOK]] · [[REVIEWS]] · [[Daily README]] · [[Inbox README]]  
**Core Prompts:** [[PROMPT_INDEX]]  
**Context Packs:** [[CTX_IDENTITY]] · [[CTX_PROJECTS]] · [[CTX_KNOWLEDGE]] · [[CTX_CONTENT]] · [[CTX_BUSINESS]] · [[CTX_LEARNING]] · [[CTX_REFERENCES]] · [[CTX_DAILY]] · [[CTX_AI_TOOLS]] · [[CTX_LOCAL_LLM]]  
**Onboarding:** [[START_HERE]] · [[ONBOARDING_GUIDE]]

---

## Purpose

`BRAIN_OS.md` is the constitution of this Digital Brain.

## Mission

Operate a lifelong second brain that remains predictable after decades of growth — without chaos, duplication, or vendor lock-in.

## First Principles

1. **One kernel** — structure and behavior are defined here; memory lives elsewhere.
2. **Canonical truth** — every fact has one home; other notes link, they do not copy.
3. **Capture before judgment** — unsorted input enters Inbox or Daily, then is routed.
4. **Commitment is expensive** — ideas are cheap; projects require structure and upkeep.
5. **Plain files win** — Markdown + folders are the source of truth for every AI host.

## Brain Architecture Summary

| Region | Path | Role |
| :--- | :--- | :--- |
| System | `_system/` | Agents, prompts, workflows, playbooks, templates |
| Identity | `00_identity/` | Who you are |
| Inbox | `01_inbox/` | Capture buffer |
| Daily | `02_daily/` | Working memory |
| Knowledge | `10_knowledge/` | Evergreen understanding |
| Learning | `11_learning/` | Study in progress |
| References | `12_references/` | Lookup cards |
| Projects | `20_projects/` | Committed deliverables |
| Ideas | `21_ideas/` | Uncommitted ideas |
| Business | `22_business/` | Ventures & ops |
| Content | `23_content/` | Content hubs |
| Logs | `30_logs/` | Episodic memory |
| Archive | `40_archive/` | Cold storage |
| Assets | `50_assets/` | Binaries |
| Indexes | `90_indexes/` | MOCs |

## Authority Hierarchy

```
BRAIN_OS.md
  > Identity
  > Project hub
  > Knowledge
  > Business
  > Daily
  > Inbox
```

## Boot Sequence

1. [[BRAIN_OS]]
2. [[BRAIN_STATE]]
3. [[PROFILE]] → [[GOALS]] → [[PREFERENCES]]
4. Matching Context Pack (`CTX_*`)
5. Cognitive Mode
6. Task memory via Brain API
7. `BRAIN_DELTA` when structure changes

New users: [[START_HERE]].

---

*Brain OS public template*
