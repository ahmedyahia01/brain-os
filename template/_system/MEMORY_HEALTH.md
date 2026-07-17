# MEMORY_HEALTH

Self-monitoring & repair policy. Part of [[MEMORY_ENGINE]].

**See also:** [[METADATA]] · [[RELATIONSHIPS]] · [[RETRIEVAL]] · [[BRAIN_API]] · [[BRAIN_STATE]] · [[LIFECYCLE]]

---

## Checks

| Check | Signal |
| :--- | :--- |
| Duplicate detection | Same/near title or alias in same type; overlapping Knowledge concepts |
| Broken links | Wiki-link target missing |
| Orphans | No relationships + outside Inbox/Daily + not in MOC |
| Metadata validation | Missing [[METADATA]] required fields |
| Relationship validation | Unknown relation verb or dead target |
| Stale notes | Active project `updated` > 14d; Inbox item > 7d; Ideas active > 90d untouched |
| State drift | [[BRAIN_STATE]] actives ≠ filesystem |
| Identity drift | Stack/goals contradict registered reality (flag only) |

## Health score (0–100)

Weights: structural integrity 25 · metadata 15 · inbox hygiene 15 · project freshness 15 · knowledge quality 10 · identity coherence 10 · duplication/orphans 10  

Store in [[BRAIN_STATE]]. Run via `RUN_HEALTH_CHECK`.

## Review cycle

| Cadence | Focus |
| :--- | :--- |
| Daily | Inbox age, today’s open loops |
| Weekly | Stale projects, triage backlog |
| Monthly | Duplicates, tag/relationship cleanup, distill candidates |
| Quarterly | Archive sweep, Identity coherence review |

## Repair policy

| Tier | AI may |
| :--- | :--- |
| **T0 Auto** | Fill missing `updated`; taxonomy typo tags; `SYNC_STATE` derived counts |
| **T1 Propose** | Moves, merges, archive suggestions |
| **T2 Human required** | Identity edits, deletes, finance, mass renames, OS migrations |
