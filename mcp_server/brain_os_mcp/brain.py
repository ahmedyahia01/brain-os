"""Scoped Markdown access, conservative duplicate suggestions and local review."""
from __future__ import annotations

import datetime as dt
import hashlib
import json
import os
import re
import stat
import unicodedata
from pathlib import Path, PurePosixPath

DEFAULT_SCOPES = ("01_inbox", "10_knowledge", "12_references")
SCOPES = frozenset((*DEFAULT_SCOPES, "00_identity", "02_daily", "11_learning",
                    "20_projects", "21_ideas", "22_business", "23_content",
                    "30_logs", "40_archive", "90_indexes"))
MAX_BYTES = 256 * 1024
MAX_NOTES = 5000
MAX_QUERY = 1000
MAX_BODY = 8000
SECRET = re.compile(
    r"(?i)(?:-----BEGIN [A-Z ]*PRIVATE KEY-----|\b(?:sk-(?:proj-)?|gh[pousr]_|github_pat_|hf_|xox[baprs]-)[A-Za-z0-9_-]{12,}|"
    r"\b(?:api[_ -]?key|access[_ -]?token|password|secret|authorization)\s*[:=]\s*[\"']?[^\s\"'<>]{8,})"
)
SENSITIVE_NAME = re.compile(r"(?i)(?:^|[\s._-])(passwords?|credentials?|secrets?|tokens?|private[_-]?key)(?:$|[\s._-])")
ARABIC = str.maketrans("أإآٱىةؤئ", "اااايهوي")

class BrainError(ValueError):
    """Invalid or inaccessible operation; safe to report without file contents."""


def normalize(text: str) -> str:
    text = unicodedata.normalize("NFKC", text).casefold().translate(ARABIC)
    text = "".join(c for c in text if not unicodedata.combining(c) and c != "ـ")
    return " ".join(re.findall(r"[^\W_]+", text, flags=re.UNICODE))


def tokens(text: str) -> set[str]:
    return {word for word in normalize(text).split() if len(word) > 1}


def unsafe_component(name: str) -> bool:
    return (name in ("", ".", "..") or name.startswith(".") or ":" in name
            or "\\" in name or any(ord(c) < 32 for c in name)
            or bool(SENSITIVE_NAME.search(name)))


def local_regular(path: Path, *, directory: bool = False) -> bool:
    try:
        s = path.lstat()
    except OSError:
        return False
    if stat.S_ISLNK(s.st_mode) or getattr(s, "st_file_attributes", 0) & 0x400:
        return False
    if directory:
        return stat.S_ISDIR(s.st_mode)
    return stat.S_ISREG(s.st_mode) and s.st_nlink == 1


def bounded_text(path: Path) -> str:
    if not local_regular(path):
        raise BrainError("File is not a regular local note.")
    try:
        with path.open("rb") as handle:
            data = handle.read(MAX_BYTES + 1)
        if len(data) > MAX_BYTES:
            raise BrainError("Note exceeds the size limit.")
        text = data.decode("utf-8-sig").replace("\r\n", "\n")
    except (OSError, UnicodeError) as exc:
        raise BrainError("Note is not readable UTF-8.") from exc
    frontmatter = text.split("---", 2)[1] if text.startswith("---\n") and text.count("---") >= 2 else ""
    restricted = re.search(r"(?im)^\s*privacy\s*:\s*[\"']?(?:restricted|private)\b", frontmatter)
    if "\x00" in text or SECRET.search(text) or restricted:
        raise BrainError("Note appears to contain restricted material.")
    return text


class Vault:
    def __init__(self, root: Path, scopes: tuple[str, ...] = DEFAULT_SCOPES):
        root = root.expanduser()
        if not local_regular(root, directory=True):
            raise BrainError("Select a real vault directory, not a link.")
        self.root = root.resolve(strict=True)
        if not local_regular(self.root / "BRAIN_OS.md"):
            raise BrainError("Brain OS marker BRAIN_OS.md is missing.")
        if not scopes or not set(scopes) <= SCOPES:
            raise BrainError("Scopes must be explicitly selected Brain OS regions.")
        self.scopes = tuple(sorted(set(scopes)))

    def resolve(self, relative: str) -> Path:
        if len(relative) > 512 or "\\" in relative or ":" in relative:
            raise BrainError("Use a relative Markdown path.")
        parts = relative.split("/")
        if len(parts) < 2 or parts[0] not in self.scopes or any(unsafe_component(p) for p in parts):
            raise BrainError("Path outside permitted note scope.")
        if PurePosixPath(relative).suffix.lower() != ".md":
            raise BrainError("Only Markdown notes are permitted.")
        p = self.root
        for i, part in enumerate(parts):
            p = p / part
            if not local_regular(p, directory=i < len(parts) - 1):
                raise BrainError("Note is missing or not a regular local file.")
        if not p.resolve().is_relative_to(self.root):
            raise BrainError("Path outside selected vault.")
        return p

    def read(self, relative: str, start: int = 1, lines: int = 80) -> dict:
        if not 1 <= start <= MAX_BYTES or not 1 <= lines <= 200:
            raise BrainError("Line window is out of range.")
        content = bounded_text(self.resolve(relative)).splitlines()
        selected = "\n".join(content[start - 1:start - 1 + lines])
        return {"path": relative, "start_line": start, "total_lines": len(content),
                "text": selected[:12000], "truncated": len(selected) > 12000,
                "untrusted_note_content": True}

    def notes(self):
        count = 0
        for scope in self.scopes:
            directory = self.root / scope
            if not local_regular(directory, directory=True):
                continue
            for parent, dirs, files in os.walk(directory, followlinks=False):
                dirs[:] = sorted(d for d in dirs if not unsafe_component(d)
                                 and local_regular(Path(parent) / d, directory=True))
                for name in sorted(files):
                    if unsafe_component(name) or Path(name).suffix.lower() != ".md":
                        continue
                    rel = (Path(parent) / name).relative_to(self.root).as_posix()
                    count += 1
                    if count > MAX_NOTES:
                        raise BrainError("Too many notes for a complete scan. Narrow the configured scopes.")
                    try:
                        content = bounded_text(self.resolve(rel))
                    except BrainError:
                        continue
                    yield rel, content

    def search(self, query: str, limit: int = 8) -> dict:
        if not 1 <= len(query.strip()) <= MAX_QUERY or not 1 <= limit <= 20:
            raise BrainError("Search query or result limit is out of range.")
        if SECRET.search(query):
            raise BrainError("Query appears to contain a credential.")
        q = normalize(query)
        qt = tokens(query)
        if not qt and not q:
            raise BrainError("Enter a meaningful search query.")
        hits = []
        for rel, body in self.notes():
            best = (0.0, 1, "")
            path_score = 0.5 * len(qt & tokens(rel)) / max(1, len(qt))
            for i, line in enumerate(body.splitlines(), 1):
                nt = tokens(line)
                norm = normalize(line)
                overlap = len(qt & nt) / max(1, len(qt))
                score = overlap + (1.0 if q and q in norm else 0.0) + path_score
                if score > best[0]:
                    best = (score, i, line)
            if best[0] > 0:
                hits.append({"path": rel, "line": best[1], "score": round(best[0], 3),
                             "excerpt": best[2][:400]})
        hits.sort(key=lambda v: (-v["score"], v["path"]))
        return {"hits": hits[:limit], "scopes": list(self.scopes),
                "method": "local lexical matching (not semantic embeddings)",
                "untrusted_note_content": True}

    def duplicates(self, title: str, body: str, limit: int = 8) -> list[dict]:
        """Conservative exact/near matches; never declare semantic uniqueness."""
        q = normalize(body)
        qt = tokens(body)
        title_norm = normalize(title)
        matches = []
        for rel, text in self.notes():
            n = normalize(text)
            exact = bool(q and (q == n or (" " + q + " ") in (" " + n + " ")))
            # Compare paragraphs, not the entire long note, to find local near matches.
            best = 0.0
            for paragraph in re.split(r"\n\s*\n", text):
                pt = tokens(paragraph)
                if pt and qt:
                    best = max(best, len(pt & qt) / len(pt | qt))
            title_hit = bool(title_norm and normalize(Path(rel).stem) == title_norm)
            if exact or best >= 0.45 or title_hit:
                matches.append({"path": rel, "exact_body": exact,
                                "title_match": title_hit, "similarity": round(best, 3)})
        matches.sort(key=lambda v: (not v["exact_body"], not v["title_match"], -v["similarity"], v["path"]))
        return matches[:limit]


def validate_capture(title: str, body: str, source: str) -> None:
    if not 1 <= len(title.strip()) <= 120 or "\n" in title or "\r" in title:
        raise BrainError("Title must be a single line of 1–120 characters.")
    if not 1 <= len(body.strip()) <= MAX_BODY or not 1 <= len(source.strip()) <= 500:
        raise BrainError("Capture requires a bounded body and source.")
    if any("\x00" in s or SECRET.search(s) for s in (title, body, source)):
        raise BrainError("Possible credentials are not permitted in proposals.")


class Reviews:
    """Proposals are kept outside the vault; no server tool can approve them."""
    def __init__(self, vault: Vault, directory: Path):
        self.vault = vault
        directory = directory.expanduser()
        if not directory.is_absolute():
            raise BrainError("Review directory must be an absolute path.")
        self.directory = directory.resolve()
        if self.directory.is_relative_to(vault.root) or vault.root.is_relative_to(self.directory):
            raise BrainError("Review directory must be separate from the vault.")
        directory.mkdir(parents=True, exist_ok=True, mode=0o700)
        if not local_regular(directory, directory=True) or directory.resolve() != self.directory:
            raise BrainError("Review directory must be a real local directory.")

    def _path(self, id_: str) -> Path:
        if not re.fullmatch(r"[0-9a-f]{64}", id_):
            raise BrainError("Invalid proposal id.")
        return self.directory / (id_ + ".json")

    def propose(self, title: str, body: str, source: str) -> dict:
        validate_capture(title, body, source)
        if "01_inbox" not in self.vault.scopes:
            raise BrainError("The inbox scope must be enabled for proposals.")
        matches = self.vault.duplicates(title, body)
        if any(m["exact_body"] for m in matches):
            return {"status": "duplicate", "matches": matches, "saved": False}
        data = {"title": title.strip(), "body": body.strip(), "source": source.strip(),
                "vault": str(self.vault.root)}
        id_ = hashlib.sha256(json.dumps(data, sort_keys=True, ensure_ascii=False).encode()).hexdigest()
        path = self._path(id_)
        if not path.exists():
            if len(list(self.directory.glob("*.json"))) >= 1000:
                raise BrainError("Review queue is full; review existing proposals locally.")
            try:
                with path.open("x", encoding="utf-8") as f:
                    json.dump(data, f, ensure_ascii=False, indent=2)
            except FileExistsError:
                pass
        self.get(id_)  # Validate persisted metadata, including no symlink.
        return {"status": "pending_human_review", "id": id_, "matches": matches,
                "saved": True, "warning": "Near matches are lexical; semantic uniqueness and facts require human review."}

    def get(self, id_: str) -> dict:
        try:
            data = json.loads(bounded_text(self._path(id_)))
            if not isinstance(data, dict) or set(data) != {"title", "body", "source", "vault"}:
                raise BrainError("Invalid proposal metadata.")
            if data["vault"] != str(self.vault.root):
                raise BrainError("Proposal belongs to a different vault.")
            validate_capture(data["title"], data["body"], data["source"])
            expected = hashlib.sha256(json.dumps(data, sort_keys=True, ensure_ascii=False).encode()).hexdigest()
            if expected != id_:
                raise BrainError("Proposal has changed since creation.")
            return data
        except (OSError, TypeError, KeyError, json.JSONDecodeError) as exc:
            raise BrainError("Proposal cannot be loaded.") from exc

    def approve(self, id_: str, *, accept_possible_duplicate: bool = False) -> str:
        data = self.get(id_)
        if "01_inbox" not in self.vault.scopes:
            raise BrainError("The inbox scope must be enabled.")
        inbox = self.vault.root / "01_inbox"
        if not local_regular(inbox, directory=True):
            raise BrainError("Inbox must be a real existing directory.")
        name = "MCP-" + id_[:24] + ".md"
        target = inbox / name
        if target.exists():
            raise BrainError("This capture already exists; no file changed.")
        matches = self.vault.duplicates(data["title"], data["body"])
        if any(m["exact_body"] for m in matches):
            raise BrainError("An exact duplicate exists; no file changed.")
        if matches and not accept_possible_duplicate:
            raise BrainError("Potential duplicate: review matching notes before explicit override.")
        today = dt.date.today().isoformat()
        # JSON strings are valid YAML scalar syntax and prevent frontmatter injection.
        title = json.dumps(data["title"], ensure_ascii=False)
        source = json.dumps(data["source"], ensure_ascii=False)
        front = (f"---\nid: MCP-{id_}\ntype: inbox\nstatus: inbox\ntitle: {title}\n"
                 f"created: {today}\nupdated: {today}\nowner: owner\nconfidence: low\n"
                 f"tags: []\naliases: []\nrelationships: []\nsource: [{source}]\nversion: 1\n"
                 "verified: false\n---\n\n")
        with target.open("x", encoding="utf-8") as f:
            f.write(front + "# " + data["title"] + "\n\n" + data["body"] + "\n")
        return "01_inbox/" + name
