# KNOWLEDGE_QUALITY

What may enter Knowledge memory. Part of [[MEMORY_ENGINE]].

**See also:** [[MEMORY_TYPES]] · [[LIFECYCLE]] · [[METADATA]] · [[BRAIN_API]] · [[TPL_Knowledge]]

---

## Qualifies as Knowledge

- Reusable without a single project/course context
- States a principle, model, procedure, or durable fact with confidence
- Can be linked from multiple future projects/content pieces
- Passes completeness minimum (standalone explanation)

## Does NOT qualify

- Raw daily events
- Uncommitted ideas
- Course transcripts / undigested highlights
- Project-only status, tasks, or transient bugs
- Brand copy drafts (Content) without extracted principle
- Lookup-only entity cards (Reference)
- Secrets/credentials

## Promotion rules

| Source | Becomes Knowledge when | API |
| :--- | :--- | :--- |
| **Learning** | Principle survives without the course/book framing | `DISTILL` → `STORE_KNOWLEDGE` |
| **Daily** | Pattern/lesson is reusable, not merely “what happened” | `DISTILL` |
| **Projects** | Post-mortem lesson or reusable technique extracted | `DISTILL` from research/status |
| **Content** | Teaching point extracted; script remains Content with `teaches` | `DISTILL` + `LINK_NOTES` |
| **Idea** | Rarely direct — usually Idea → Project/Content first | — |

## Quality dimensions

Freshness · Completeness · Confidence · Source quality · Verification · Relationships · Reusability

Gate: set `confidence`, `domain`, `source`, and reusability before store. Prefer update-in-place over duplicates ([[MEMORY_HEALTH]]).
