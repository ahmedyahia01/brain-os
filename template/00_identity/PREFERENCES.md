---
id: ID-PREFERENCES
title: PREFERENCES
type: identity
status: active
owner: owner
tags: [identity]
---

# PREFERENCES

**Related:** [[PROFILE]] · [[GOALS]] · [[VALUES]] · [[BRAND]] · [[BRAIN_OS]] · [[AGENT_CONTRACT]]

## How AI should communicate

| Preference | Value |
| :--- | :--- |
| **Tone** | `{{AI_RESPONSE_STYLE}}` (default: direct, precise) |
| **Language** | `{{PREFERRED_LANGUAGE}}` |
| **Uncertainty** | Say **Unknown** — never invent Identity facts |

## Workflow preferences

| Preference | Value |
| :--- | :--- |
| **Boot order** | [[BRAIN_OS]] → [[BRAIN_STATE]] → [[PROFILE]] → [[GOALS]] → [[PREFERENCES]] → matching CTX_* → mode → task memory → `BRAIN_DELTA` |
| **Writes** | Brain API only; one canonical home per fact |

## Rules AI always follows

1. Read [[BRAIN_OS]] first.
2. Treat Identity as canon.
3. Mark gaps as **Unknown**.
4. Never invent personal facts.
5. End structural sessions with `BRAIN_DELTA`.

## Rules AI never breaks

1. Never invent Identity data.
2. Never silently overwrite [[PROFILE]] / [[GOALS]] without owner intent.
3. Never skip Boot.
4. Never present guesses as verified facts.

---

*Public template*
