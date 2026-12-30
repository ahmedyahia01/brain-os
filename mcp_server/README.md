# Brain OS MCP — 0.1.0 preview

A small, local-first Model Context Protocol server for the existing Brain OS
Markdown vault. Use the same notes across MCP-compatible AI hosts without
rebuilding your context for each assistant.

## What works

- Scoped Markdown search and bounded note retrieval, including Arabic
  diacritic/alef normalization and English case folding.
- Exact duplicate blocking and lexical near-duplicate *suggestions*.
- Optional, separate local proposal queue for sourced captures.
- Human-only CLI review and approval into the existing Inbox. It never overwrites
  an existing note and never updates canonical notes automatically.
- Standard MCP stdio transport; no network listener, embedding provider, API key,
  telemetry, or proprietary model dependency.

This is a developer preview, not an Obsidian plugin or semantic memory engine
yet. There is no automatic cross-host synchronization other than using the same
vault on the same computer.

## Install locally

Python 3.10+ and an installed Brain OS vault containing `BRAIN_OS.md` are required.
First follow [the repository's vault installation instructions](../README.md).
From the cloned repository:

```sh
python -m venv .venv
# Linux/macOS:
source .venv/bin/activate
# Windows PowerShell instead: .\.venv\Scripts\Activate.ps1
python -m pip install -e ./mcp_server
brain-os-mcp --vault "/absolute/path/to/Brain OS" serve
```

The last command waits for a client over stdio; Ctrl+C exits. On Windows you can
use the absolute `.venv\Scripts\python.exe` without activating a virtual environment.

## Connect to a compatible MCP host

Use the host's local **stdio** configuration (for example its MCP JSON file).
Replace all example paths with yours. A single host process gets access only to
the regions you configure for that process.

```json
{
  "mcpServers": {
    "brain-os": {
      "command": "/absolute/path/to/brain-os/.venv/bin/python",
      "args": ["-m", "brain_os_mcp", "--vault", "/absolute/path/to/Brain OS", "serve"]
    }
  }
}
```

On Windows, the command might be
`C:\\path\\to\\brain-os\\.venv\\Scripts\\python.exe` and paths inside JSON require
double backslashes. Restart the host after configuration. Ask it: “Search Brain
OS for camera movement and show me the matching note path.” Hosts that require
remote HTTP connectors are not supported by this local stdio preview.

Default scopes: `01_inbox`, `10_knowledge`, `12_references`. Explicit scopes replace
the defaults; repeat `--scope` to select each permitted region. Example:
`--scope 10_knowledge --scope 12_references`. Identity, projects, business, daily
notes, logs and other regions are excluded unless deliberately selected.
System files, hidden files, and non-Markdown assets are never exposed by MCP.

## Human review (optional)

Enable the proposal tool only if you want captures queued for review. Choose an
absolute, private review directory **outside** the vault and outside any public
repository or synced/shared folder. Do not place personal data in the public
template. Add these arguments before `serve` in the host config:

```text
--review-dir /absolute/private/reviews
```

The agent may call `propose_capture(title, body, source)`. It receives an ID
and possible matches, and writes a JSON proposal outside your vault. It cannot
approve or directly edit a note using any MCP tool.

Inspect and approve from your own terminal:

```sh
brain-os-mcp --vault "/absolute/path/to/Brain OS" --review-dir "/absolute/private/reviews" show PROPOSAL_ID
brain-os-mcp --vault "/absolute/path/to/Brain OS" --review-dir "/absolute/private/reviews" approve PROPOSAL_ID --confirm PROPOSAL_ID
```

Use the actual proposal ID from the tool response. Check factual accuracy,
sources and semantic duplicates before approving. If a near match exists,
approval stops unless a human explicitly adds `--accept-possible-duplicate`.
An exact body match always blocks approval. A reviewed capture is marked
`confidence: low`, `verified: false` and routed into `01_inbox` for the existing
Brain OS triage workflow. It does not rewrite the kernel, identity, indexes,
frontmatter of old notes, or state. Proposal JSON remains available locally
for review; remove only records you no longer need using your usual file manager.

## Security and limitations

- MCP is a data boundary, not a sandbox for the entire host. Operate under a
  normal non-admin OS user; other tools in that host might have broader access.
- Grant read access only to notes you are willing to send to the chosen AI host.
  This server makes no outbound requests, but the AI host itself may transmit
  retrieved content. Do not configure sensitive directories unless intended.
- Symlinks, junctions, hard-linked files, traversal, hidden paths, non-Markdown
  notes, oversized files, and recognizable secret patterns are skipped or denied;
  notes explicitly marked `privacy: private` or `privacy: restricted` are refused.
- Credential detection is heuristic, **not** a guarantee. Keep all credentials,
  customer data and sensitive financial records out of exposed regions.
- The vault and review directory must be trusted local directories; this is not
  hardened against another hostile process concurrently replacing filesystem
  entries. Do not share writable vault paths with untrusted processes.
- Search scans permitted regions only, skips unreadable or oversized notes, and
  uses lexical matching, not embeddings or cross-language paraphrase detection.
  An empty result does not prove a fact is new. Review the broader vault for
  duplicates and contradictions using existing Brain OS rules.
- Limits: 5,000 candidates per scan, 256 KiB per note, bounded returned excerpts,
  1,000 queued proposals, 8,000 characters per proposed body.

## Development and tests

```sh
cd mcp_server
python -m unittest discover -s tests -v
```

The suite uses only temporary fictional vaults. It tests actual MCP stdio client
initialization, tools discovery, search, denied paths, and proposals in addition
to unit tests. CI runs the suite on Windows, Linux, and macOS.

## بالعربي

الإضافة بتوصل المساعد اللي بيدعم MCP بعقل Brain OS المحلي، عشان يبحث في ملاحظاتك
المسموح بها بالعربي والإنجليزي، من غير نسخ العقل كله لكل مساعد. الوضع الافتراضي
قراءة فقط. لو فعّلت قائمة الاقتراحات، المساعد يقترح إضافة ومعاها مصدرها، لكن إنت
اللي تراجع وتوافق من الطرفية قبل ما تدخل صندوق الوارد. كشف التكرار حاليًا نصي
وتقريبي؛ مش بديل عن المراجعة بالمعنى، ولا بيفتح أي ملاحظات خاصة تلقائيًا.

Licensed under the [repository MIT license](../LICENSE).
