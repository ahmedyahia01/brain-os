# Security

## Reporting

If you discover private data or a vulnerability in this **public** repository, please open a GitHub security advisory or private report to the maintainers. Do not commit private content into PRs.

## Secrets

Never store API keys, tokens, or passwords in the vault. Prefer OS secret stores / `.env` files that remain gitignored (and ideally outside the vault).

## Scope

Installers refuse admin/root elevation and refuse silent overwrite of non-empty destinations.
