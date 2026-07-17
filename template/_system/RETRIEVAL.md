# RETRIEVAL

Retrieval rules for every AI host. Part of [[MEMORY_ENGINE]].

**See also:** [[ROUTING]] · [[MEMORY_TYPES]] · [[BRAIN_API]] · [[MEMORY_HEALTH]] · [[BRAIN_STATE]]

---

## Default priority order

```
[[BRAIN_OS]]          Kernel rules
    ↓
[[BRAIN_STATE]]       Live pointers, focus, actives, health
    ↓
Identity              [[PROFILE]] [[GOALS]] [[PREFERENCES]] (+ [[BRAND]]/[[VALUES]] if needed)
    ↓
Matching CTX_*        Context Pack summary (NOT source of truth)
    ↓
Indexes               MOCs (`90_indexes/`)
    ↓
Project hub / status  Active project navigation
    ↓
Knowledge             Evergreen concepts
    ↓
Reference             Lookup cards
    ↓
Business              Ops / venture canon
    ↓
Content / Ideas / Learning / Daily
    ↓
Archive               Last resort
```

**Context Packs** (`_system/context/`): load the matching `CTX_*` before opening project bodies or knowledge notes. Prefer pack → MOC → hub → Top-K canon notes.

## When each layer is searched

| Layer | Search when |
| :--- | :--- |
| Kernel | Always (boot); behavior/routing questions |
| State | Always (boot); what is active now |
| Identity | Always (boot); who/goals/voice/rules |
| Context Pack (CTX_*) | When a matching domain/task pack exists — before MOC/project/knowledge bodies |
| Memory Engine | Before writes, triage, search design |
| Indexes | Navigation / “what exists in domain X” |
| Projects | Task mentions a deliverable or active work |
| Knowledge | Conceptual / how-to / reusable truth |
| Reference | Entity lookup (tool, person, hardware…) |
| Business | Money, clients, metrics, venture ops |
| Content | Scripts, hooks, teaching pieces |
| Ideas | Possibilities, not commitments |
| Learning | Study context, unfinished courses |
| Daily | What happened / open loops today |
| Archive | Historical reconstruction only |

## Ranking signals

Authority · freshness · textual/alias match · mode fit · `confidence` · hub centrality − duplication penalty.

## Conflict & confidence

Follow [[LIFECYCLE]] authority. Return `high|medium|low` confidence. If low: expand one hub hop or ask — never invent.

## Fallbacks

Exact id/slug → title/alias → tags/type → MOC browse → ask owner → `CAPTURE` for later triage.

## Never load by default

Full archive trees · asset binaries · entire knowledge crawl · all rejected ideas · unrelated project bodies.
