# MEMORY_ENGINE

Brain Memory Engine v1.0.0 — infrastructure hub. Not personal memory.

**Kernel:** [[BRAIN_OS]] · [[BRAIN_STATE]] · [[BRAIN_CHANGELOG]]  
**Identity:** [[PROFILE]] · [[GOALS]] · [[PREFERENCES]]  
**Specs:** [[MEMORY_TYPES]] · [[ROUTING]] · [[LIFECYCLE]] · [[METADATA]] · [[RELATIONSHIPS]] · [[RETRIEVAL]] · [[KNOWLEDGE_QUALITY]] · [[MEMORY_HEALTH]] · [[BRAIN_API]]  
**Templates:** [[TPL_Knowledge]] · [[TPL_Reference]] · [[TPL_Idea]] · [[TPL_Project]] · [[TPL_Decision]] · [[TPL_Meeting]] · [[TPL_Daily]] · [[TPL_Content]] · [[TPL_Learning]] · [[TPL_System]] · [[TPL_QuickCapture]]  
**Agents:** [[AGENT_CONTRACT]] · [[COGNITIVE_MODES]] · [[AUTOMATION_REGISTRY]] · [[SESSION_PROTOCOL]]  
**Daily OS:** [[MOC_Home]] · [[BRAIN_PLAYBOOK]] · [[REVIEWS]] · [[README]]

---

## Purpose

Define how memory is typed, routed, stored, related, retrieved, and maintained so every AI uses the same rules.

## Versions

| Component | Version |
| :--- | :--- |
| Memory Engine | `1.0.0` |
| Metadata | `1.0.0` |
| Templates | `1.0.0` |
| Relationships | `1.0.0` |
| Brain API | `1.0.0` |

## Load Order (after Identity boot)

```
[[MEMORY_ENGINE]]
    ↓
[[ROUTING]] / [[BRAIN_API]]   ← when writing or classifying
[[RETRIEVAL]]                 ← when searching
[[METADATA]] + matching TPL_* ← when creating notes
```

## Non-goals

Does not store owner knowledge, projects, or daily content. Those are later memory fills.
