# RELATIONSHIPS

Official relationship vocabulary v1.0.0. Part of [[MEMORY_ENGINE]].

**See also:** [[METADATA]] · [[RETRIEVAL]] · [[BRAIN_API]] · [[MEMORY_HEALTH]]

---

## Rules

1. Use only vocabulary below in `relationships` metadata and prose link labels when typed.
2. Prefer hubs (project hub notes, MOCs) over mesh linking everything.
3. Every edge has direction: `from --relation--> to`.
4. No self-links as relationships.
5. `related_to` is last resort when no precise verb fits.

## Vocabulary

| Relation | Meaning | Typical from → to |
| :--- | :--- | :--- |
| `supports` | A strengthens or enables B | Idea/Knowledge → Goal/Project |
| `implements` | A is a concrete realization of B | Project/Content → Idea/Knowledge |
| `depends_on` | A cannot proceed without B | Project → Reference/Knowledge |
| `related_to` | Loose association | Any → Any |
| `created_from` | A was spawned from B | Project → Idea; Note → Daily |
| `derived_from` | A is distilled/adapted from B | Knowledge → Learning/Daily |
| `supersedes` | A replaces B as current truth | Decision/Knowledge → older note |
| `blocked_by` | A is waiting on B | Task/Project → Dependency |
| `parent` | A structurally contains B | Project → child note |
| `child` | A belongs under B | Note → Project hub |
| `member_of` | A is part of a set/collection | Note → MOC/Venture |
| `reference_for` | A is the lookup card used by B | Reference → Project |
| `teaches` | A instructs the concept in B | Content → Knowledge |
| `documents` | A records/explains B | Decision/Status → Project |
| `blocks` | A prevents progress on B (inverse narrative of blocked_by) | Risk → Project |

## Storage form

```yaml
relationships:
  - target: "note-id-or-wikilink-title"
    relation: depends_on
```

Also create matching wiki-links in body for Graph View.
