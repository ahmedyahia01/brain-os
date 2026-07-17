# Template Variables

Exact placeholders used by Brain OS public template and installers.

| Placeholder | Meaning | Typical home |
| :--- | :--- | :--- |
| `{{DISPLAY_NAME}}` | How AI addresses you | [[PROFILE]] |
| `{{PREFERRED_LANGUAGE}}` | Working language | [[PROFILE]] · [[PREFERENCES]] |
| `{{ROLE_1}}` | Primary role | [[PROFILE]] |
| `{{OCCUPATION}}` | Occupation | [[PROFILE]] |
| `{{CURRENT_GOAL}}` | One active goal / focus | [[GOALS]] · [[BRAIN_STATE]] |
| `{{AI_RESPONSE_STYLE}}` | Tone / style | [[PREFERENCES]] · [[BRAND]] |
| `{{BRAND_NAME}}` | Public brand if any | [[BRAND]] |

## Replacement rules

1. Replace **only** documented exact placeholders.
2. If unknown, write `Unknown` — do not invent.
3. Do not replace inside code fences that demonstrate the placeholder syntax in docs (except vault Identity files when user answered).
