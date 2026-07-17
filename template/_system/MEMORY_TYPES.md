# MEMORY_TYPES

Canonical note types for Brain OS. Part of [[MEMORY_ENGINE]].

**See also:** [[METADATA]] · [[LIFECYCLE]] · [[ROUTING]] · [[BRAIN_API]] · [[TPL_System]]

---

| Type | Path home | Authority | Lifecycle role | Ownership |
| :--- | :--- | :--- | :--- | :--- |
| **Identity** | `00_identity/` | Highest memory (below Kernel) | Stable; rare edits; Decision-gated for goals | Owner only; AI updates only with explicit intent |
| **Knowledge** | `10_knowledge/` | High (evergreen truth) | Distilled; promote from Learning/Daily/Projects | Shared canon; one concept one note |
| **Reference** | `12_references/` | Medium (lookup facts) | Stable cards; update in place | Entity owner (tool/person/hardware card) |
| **Project** | `20_projects/{slug}/` | High within its scope | Active → maintain → archive | Project slug; uniquely named hub note is required |
| **Idea** | `21_ideas/{active\|incubating\|rejected}/` | Low–medium | Incubate → promote/reject/archive | Creative sandbox; not delivery canon |
| **Learning** | `11_learning/` | Medium (pre-canon) | Raw → distill → Knowledge or discard | Study item; not evergreen until distilled |
| **Business** | `22_business/` | High for ops/finance/venture facts | Operational; Decision-gated for material changes | Venture/ops canon |
| **Content** | `23_content/` | Medium (expression) | Draft → publish → archive/published | Channel/piece; Brand-constrained |
| **Decision** | `00_identity/decisions/` or `20_projects/.../decisions/` | High (judgment record) | Append-only preference; supersede via link | Scope = identity \| project \| business |
| **Daily** | `02_daily/` | Low (working/episodic) | Day buffer; never overrides Identity/Knowledge | Calendar date |
| **Archive** | `40_archive/` | Frozen historical | Cold; recoverable; not active retrieval default | Preserves prior type + reason |
| **System** | `_system/` + controllers | Kernel-adjacent | OS evolution via Changelog | Brain OS maintainers / AI under Kernel rules |

## Authority notes

- Type does not beat [[BRAIN_OS]] authority hierarchy.
- Daily / Idea / Learning never silently overwrite Identity, Project hub notes, or verified Knowledge.
- Archive does not delete authority history; it removes activeness.

## Type selection rule

If two types fit, choose the **higher-commitment** home only when commitment exists; otherwise stay lower (Idea/Learning/Daily/Inbox) until [[ROUTING]] promotes.
