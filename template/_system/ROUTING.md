# ROUTING

Information Routing Engine v1.0.0. Part of [[MEMORY_ENGINE]].

**See also:** [[MEMORY_TYPES]] · [[LIFECYCLE]] · [[METADATA]] · [[BRAIN_API]] · [[RETRIEVAL]] · [[BRAIN_STATE]]

---

## Pipeline

```
Incoming Information
    ↓
Classification          ← type + intent + commitment level
    ↓
Destination             ← folder + note type + template
    ↓
Metadata                ← [[METADATA]] required fields
    ↓
Relationships           ← [[RELATIONSHIPS]] vocabulary
    ↓
Storage                 ← write via [[BRAIN_API]] + matching TPL_*
    ↓
Index Update            ← MOCs / hubs when present (Phase 5+)
    ↓
State Update            ← [[BRAIN_STATE]] if actives/inbox/focus/health change
    ↓
Ready
```

## Classification questions (in order)

1. Identity / goals / values / brand / preferences? → Identity  
2. Unsorted / temporary capture? → `01_inbox/` (`CAPTURE`)  
3. Dated event / today working note? → Daily (`LOG_EVENT`)  
4. Lasting choice + rationale? → Decision  
5. Committed deliverable work? → Project  
6. Uncommitted possibility? → Idea  
7. Money / clients / venture ops / metrics? → Business  
8. Script / hook / module / post? → Content  
9. Study in progress? → Learning  
10. Reusable principle? → Knowledge (`STORE_KNOWLEDGE`)  
11. Lookup entity (person/tool/hardware/vendor/link/checklist)? → Reference  
12. OS/prompt/SOP/template/agent rule? → System  
13. Inactive but keep? → Archive  
14. Else → Inbox `#needs-triage`

## Destination map (summary)

| Class | Destination |
| :--- | :--- |
| Identity | `00_identity/` |
| Inbox | `01_inbox/` |
| Daily | `02_daily/YYYY-MM-DD.md` |
| Knowledge | `10_knowledge/domains/{domain}/` or `concepts/` |
| Learning | `11_learning/{courses\|books\|tutorials\|notes-raw}/` |
| Reference | `12_references/{people\|tools\|hardware\|vendors\|links\|checklists}/` |
| Project | `20_projects/{slug}/` |
| Idea | `21_ideas/{active\|incubating\|rejected}/` |
| Business | `22_business/{ventures\|finance\|operations\|metrics\|clients\|offers}/` |
| Content | `23_content/{youtube\|facebook\|academy-modules\|scripts\|hooks\|published}/` |
| Decision | Identity or Project `decisions/` |
| System | `_system/` |
| Archive | `40_archive/...` |

## Ambiguity

Prefer higher authority only when commitment is explicit. Otherwise Inbox + candidates. Never duplicate canonical facts across destinations — link instead.
