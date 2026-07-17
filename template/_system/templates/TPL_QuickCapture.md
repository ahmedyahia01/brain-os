---
id: ""
type: inbox
status: inbox
title: ""
created: YYYY-MM-DD
updated: YYYY-MM-DD
owner: owner
confidence: low
tags: []
aliases: []
relationships: []
source: []
version: 1
capture_kind: idea
summary: ""
---

# Quick Capture — {{title}}

**OS:** [[BRAIN_OS]] · **Routing:** [[ROUTING]] · **API:** [[BRAIN_API]] · **Inbox:** [[Inbox README]] · **Home:** [[MOC_Home]]

## Capture kind

Choose one: `idea` · `task` · `question` · `link` · `reference` · `meeting` · `voice_note` · `image` · `research` · `prompt`

**Selected:** 

## Body

## Routing destination

| Kind | Destination | Next API |
| :--- | :--- | :--- |
| idea | `21_ideas/active/` | `CREATE_IDEA` |
| task | Project tasks or Daily open loops | `LOG_EVENT` / `UPDATE_STATUS` |
| question | Inbox → Research/Learning | `TRIAGE` → Learning |
| link | `12_references/links/` | `STORE_REFERENCE` |
| reference | `12_references/{kind}/` | `STORE_REFERENCE` |
| meeting | Meeting note + Daily pointer | [[TPL_Meeting]] · `LOG_EVENT` |
| voice_note | Inbox or `50_assets/audio/` + note | `CAPTURE` |
| image | `50_assets/images/` + note | `CAPTURE` |
| research | `11_learning/notes-raw/` | Learning update |
| prompt | `_system/prompts/` | System note |

**Chosen destination:** 

## Triage status

- [ ] Captured
- [ ] Routed
- [ ] Links added
- [ ] Inbox closed
