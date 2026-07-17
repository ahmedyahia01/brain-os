---
id: SYS-20260717-cognitive-modes
type: system
status: active
title: COGNITIVE_MODES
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
summary: Official cognitive modes for Brain OS sessions.
---

# COGNITIVE_MODES

Official thinking modes. Modes change loading and behavior — not folders.

**OS:** [[BRAIN_OS]] · **State:** [[BRAIN_STATE]] · **Contract:** [[AGENT_CONTRACT]] · **API:** [[BRAIN_API]] · **Retrieval:** [[RETRIEVAL]]

---

### Thinking
- **Purpose:** Clarify options; classify; reason without premature commitment  
- **Required:** Boot core · [[ROUTING]] if placing info  
- **Optional:** [[MOC_Home]] · related Ideas  
- **Search priority:** Knowledge → Ideas → Projects  
- **Allowed API:** `SEARCH_MEMORY` · `CAPTURE` · `CREATE_IDEA` · `EXPORT_CONTEXT`  
- **Behavior:** Ask sharper questions; prefer Idea over Project  
- **Exit:** Intent clear enough to switch mode or route  

### Planning
- **Purpose:** Sequence milestones and plans  
- **Required:** Boot · project hub · roadmap · [[GOALS]]
- **Optional:** Decisions · blockers  
- **Search priority:** Projects → Goals → Dependencies  
- **Allowed API:** `PLAN_PROJECT` · `UPDATE_STATUS` · `CREATE_DECISION` · `LINK_NOTES`  
- **Behavior:** Mark assumptions; no fake completion  
- **Exit:** Roadmap/status updated or plan delivered  

### Research
- **Purpose:** Gather sources into Learning/References  
- **Required:** Boot · Learning target · [[KNOWLEDGE_QUALITY]]  
- **Optional:** existing References  
- **Search priority:** References → Learning → Knowledge  
- **Allowed API:** Learning updates · `STORE_REFERENCE` · `CAPTURE` · propose `DISTILL`  
- **Behavior:** Cite sources; delay evergreen store  
- **Exit:** Sources captured + distill queue listed  

### Coding
- **Purpose:** Software/build work with project memory  
- **Required:** Boot · project hub · status
- **Optional:** tool References · tech Knowledge  
- **Search priority:** Project → References → Knowledge  
- **Allowed API:** `UPDATE_STATUS` · `CREATE_DECISION` · `LOG_EVENT` · `LINK_NOTES`  
- **Behavior:** Minimal brand/content load; precise status  
- **Exit:** Code task done + status/delta recorded  

### Writing
- **Purpose:** Non-teaching prose drafts  
- **Required:** Boot · target Content/Knowledge note  
- **Optional:** related Knowledge  
- **Search priority:** Knowledge → Content  
- **Allowed API:** `CREATE_CONTENT` · `UPDATE_MEMORY` · `LINK_NOTES`  
- **Behavior:** No invented facts  
- **Exit:** Draft saved  

### Teaching
- **Purpose:** Educational / public teaching copy  
- **Required:** Boot · [[BRAND]] · [[GOALS]] · Content hub  
- **Optional:** Knowledge to teach  
- **Search priority:** Brand → Knowledge → Content  
- **Allowed API:** `CREATE_CONTENT` · `LINK_NOTES` · propose `DISTILL`  
- **Behavior:** Enforce [[BRAND]] voice  
- **Exit:** Draft + brand check  

### Learning
- **Purpose:** Absorb study material  
- **Required:** Boot · Learning note  
- **Optional:** References  
- **Search priority:** Learning → References  
- **Allowed API:** Learning updates · `CAPTURE` · schedule `DISTILL`  
- **Behavior:** Raw allowed; don’t pollute Knowledge early  
- **Exit:** Notes saved + distill candidates  

### Business
- **Purpose:** Venture, ops, clients, metrics definitions  
- **Required:** Boot · venture/business note · [[GOALS]]  
- **Optional:** [[BRAND]]  
- **Search priority:** Business → Goals → Projects  
- **Allowed API:** business updates (non-finance T1) · `CREATE_DECISION` · finance = T2 only  
- **Behavior:** High caution; no fabricated numbers  
- **Exit:** Verified ops update or proposal  

### Review
- **Purpose:** Critique quality and compliance  
- **Required:** Boot · targets · [[MEMORY_HEALTH]]  
- **Optional:** MOCs  
- **Search priority:** Target → related → MOC  
- **Allowed API:** `RUN_HEALTH_CHECK` · `REVIEW_PROJECT` · T0 fixes · T1 proposals  
- **Behavior:** Checklist-driven; critical  
- **Exit:** Findings + proposals  

### Reflection
- **Purpose:** Lessons, meaning, direction  
- **Required:** Boot · [[GOALS]] · [[VALUES]] · recent Daily/DEC  
- **Optional:** Knowledge lessons  
- **Search priority:** Episodic → Goals → Knowledge  
- **Behavior:** Slow; distill lessons; Goals change = T2  
- **Allowed API:** `LOG_EVENT` · `DISTILL` · propose `UPDATE_GOALS`  
- **Exit:** Lessons captured or Decision proposed  

### Execution
- **Purpose:** Ship concrete tasks now  
- **Required:** Boot · project tasks/status · Daily  
- **Optional:** minimal refs  
- **Search priority:** Project tasks only  
- **Allowed API:** `UPDATE_STATUS` · `LOG_EVENT` · `LINK_NOTES`  
- **Behavior:** Short loops; no architecture digressions  
- **Exit:** Task done + delta  

### Creative
- **Purpose:** Divergent ideation  
- **Required:** Boot · Ideas area  
- **Optional:** [[BRAND]]  
- **Search priority:** Ideas → Content → Knowledge  
- **Allowed API:** `CREATE_IDEA` · `CAPTURE` · light Content sparks  
- **Behavior:** Defer judgment; no fake projects  
- **Exit:** Ideas stored  

---

**Switching modes:** Re-budget context; drop irrelevant notes; declare new mode in BRAIN_READY.
