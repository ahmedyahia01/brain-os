# BRAIN_API

Logical Brain operations v1.0.0. No code. Part of [[MEMORY_ENGINE]].

**See also:** [[ROUTING]] · [[LIFECYCLE]] · [[METADATA]] · [[RETRIEVAL]] · [[MEMORY_HEALTH]] · [[BRAIN_STATE]]

---

### `CREATE_PROJECT`
- **Purpose:** Commit a deliverable workspace.  
- **Inputs:** `slug`, `title`, `intent`, `stage?`  
- **Outputs:** project path, hub note id
- **Rules:** unique slug; commitment required; use [[TPL_Project]]; soft-cap actives  
- **Side effects:** [[BRAIN_STATE]] actives; Daily mention; future MOC_Projects  

### `CREATE_IDEA`
- **Purpose:** Store uncommitted possibility.  
- **Inputs:** `title`, `summary`, `domain?`  
- **Outputs:** idea path/id  
- **Rules:** [[TPL_Idea]]; not a project; status active|incubating  
- **Side effects:** optional Daily link  

### `STORE_KNOWLEDGE`
- **Purpose:** Write evergreen Knowledge.  
- **Inputs:** `concept`, `content`, `domain`, `sources?`, `confidence`  
- **Outputs:** knowledge id  
- **Rules:** pass [[KNOWLEDGE_QUALITY]]; search duplicates first; [[TPL_Knowledge]]  
- **Side effects:** relationships; future Knowledge MOC  

### `STORE_REFERENCE`
- **Purpose:** Entity lookup card.  
- **Inputs:** `entity_kind`, `name`, `facts`  
- **Outputs:** reference id  
- **Rules:** one card per entity; [[TPL_Reference]]  
- **Side effects:** link consumers via `reference_for`  

### `UPDATE_MEMORY`
- **Purpose:** Patch canonical note in place.  
- **Inputs:** `target`, `patch`, `reason`  
- **Outputs:** updated revision  
- **Rules:** authority hierarchy; Identity needs explicit intent; bump `updated`/`version`  
- **Side effects:** optional Decision; Daily pointer  

### `SEARCH_MEMORY`
- **Purpose:** Ranked retrieval.  
- **Inputs:** `query`, `scope?`, `k?`  
- **Outputs:** hits + confidence  
- **Rules:** follow [[RETRIEVAL]]; no archive dumps by default  
- **Side effects:** none (session-only)  

### `LOG_EVENT`
- **Purpose:** Episodic / daily capture.  
- **Inputs:** `summary`, `date?`, `related[]?`  
- **Outputs:** Daily anchor  
- **Rules:** [[TPL_Daily]]; events ≠ Knowledge  
- **Side effects:** Daily note create/update  

### `ARCHIVE_ITEM`
- **Purpose:** Cold-store without delete.  
- **Inputs:** `id`, `reason`, `successor?`  
- **Outputs:** archive path  
- **Rules:** require reason; preserve id; update links  
- **Side effects:** remove from STATE actives; MOC updates when present  

### `DELETE_ITEM`
- **Purpose:** Hard delete (rare).  
- **Inputs:** `id`, `reason`, `confirmation`  
- **Outputs:** deletion record  
- **Rules:** default deny for Identity/Knowledge evergreen/finance; prefer archive  
- **Side effects:** link repair list; Changelog if system-level  

### `PROMOTE_IDEA`
- **Purpose:** Idea → Project commitment gate.  
- **Inputs:** `idea_id`, `slug`, `intent`  
- **Outputs:** project id  
- **Rules:** calls `CREATE_PROJECT`; link `created_from`  
- **Side effects:** idea status/links; STATE actives  

### `DISTILL`
- **Purpose:** Extract reusable Knowledge from Learning/Daily/Project/Content.  
- **Inputs:** `source_id`, `concept`, `domain`  
- **Outputs:** knowledge id or proposal  
- **Rules:** [[KNOWLEDGE_QUALITY]]; `derived_from` link  
- **Side effects:** `STORE_KNOWLEDGE`  

### `UPDATE_STATUS`
- **Purpose:** Refresh project status only.  
- **Inputs:** `slug`, `status_patch`  
- **Outputs:** status revision  
- **Rules:** do not invent completed work  
- **Side effects:** project `updated`; STATE if needed  

### `CREATE_DECISION`
- **Purpose:** Durable decision record.  
- **Inputs:** `statement`, `rationale`, `consequences`, `scope`  
- **Outputs:** `DEC-...` id  
- **Rules:** [[TPL_Decision]]; Identity/Business scope = high ceremony  
- **Side effects:** update affected canon; Daily pointer  

### `RUN_HEALTH_CHECK`
- **Purpose:** Evaluate memory health.  
- **Inputs:** `scope?`  
- **Outputs:** score + issues  
- **Rules:** [[MEMORY_HEALTH]]  
- **Side effects:** write score to [[BRAIN_STATE]]  

### `SYNC_STATE`
- **Purpose:** Rebuild derived [[BRAIN_STATE]] fields.  
- **Inputs:** none / `force?`  
- **Outputs:** synced state  
- **Rules:** do not invent focus; derive actives/inbox counts  
- **Side effects:** [[BRAIN_STATE]] update  

### `EXPORT_CONTEXT`
- **Purpose:** Minimal context pack for another AI/host.  
- **Inputs:** `task`, `mode?`  
- **Outputs:** ordered file list / stubs  
- **Rules:** [[RETRIEVAL]] budgets; never whole vault  
- **Side effects:** none  

### Also standard

`CAPTURE` · `TRIAGE` · `CREATE_CONTENT` · `LINK_NOTES` · `UPDATE_GOALS` · `PLAN_PROJECT` · `REVIEW_PROJECT` — same contract style; follow [[ROUTING]] + matching templates.
