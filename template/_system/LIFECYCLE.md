# LIFECYCLE

Memory lifecycle & conflict rules. Part of [[MEMORY_ENGINE]].

**See also:** [[ROUTING]] · [[MEMORY_TYPES]] · [[MEMORY_HEALTH]] · [[BRAIN_API]] · [[KNOWLEDGE_QUALITY]]

---

## Stages

| Stage | Meaning | Typical API |
| :--- | :--- | :--- |
| **Capture** | Raw intake; untrusted | `CAPTURE`, `LOG_EVENT` |
| **Process** | Classify + route | `TRIAGE` + create/store ops |
| **Store** | Canonical write | `STORE_*`, `CREATE_*` |
| **Update** | Patch in place | `UPDATE_MEMORY`, `UPDATE_STATUS`, `UPDATE_GOALS` |
| **Promote** | Raise commitment or distill | `PROMOTE_IDEA`, `DISTILL` |
| **Archive** | Cold retain | `ARCHIVE_ITEM` |
| **Delete** | Rare hard remove | `DELETE_ITEM` (confirmation) |
| **Recovery** | Restore from archive/trash policy | Manual / future `RESTORE_ITEM` |
| **Versioning** | Track meaning changes | `version` + `updated`; Decisions for material shifts |
| **Conflict Resolution** | Two truths disagree | Authority hierarchy + confidence/freshness |

## Authority hierarchy (conflicts)

```
[[BRAIN_OS]]
  > Identity ([[PROFILE]] [[GOALS]] [[VALUES]] [[BRAND]] [[PREFERENCES]])
  > Project hub
  > Knowledge
  > Business operations
  > Daily / Logs
  > Inbox
```

Same layer: higher `confidence` + newer `verified`/`updated` wins; else flag conflict — do not silent overwrite.

## Promotion paths

| From | To | When |
| :--- | :--- | :--- |
| Idea | Project | Explicit commitment + slug |
| Learning | Knowledge | Principle reusable without course context |
| Daily | Knowledge / Decision / Reference | Distilled truth or lasting choice/fact |
| Project research | Knowledge | Lesson survives the project |
| Content | Knowledge | Teaching principle extracted (content stays Content) |
| Active | Archive | Done, abandoned, or superseded |

## Versioning rules

- Bump note `version` on material meaning change.
- Prefer `supersedes` relationship over silent rewrite of Decisions.
- OS changes record in [[BRAIN_CHANGELOG]], not in content notes.
