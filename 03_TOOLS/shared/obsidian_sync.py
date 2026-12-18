#!/usr/bin/env python3
"""Safe Obsidian vault inspection, pre-research search, and approval-gated additive sync.

Usage:
    python 03_TOOLS/shared/obsidian_sync.py inspect [--vault PATH]
    python 03_TOOLS/shared/obsidian_sync.py search --query "topic terms" [--vault PATH]
    python 03_TOOLS/shared/obsidian_sync.py sync --staged DIR --log FILE [--vault PATH] [--approve]
"""

from __future__ import annotations

import argparse
import sys
from datetime import datetime
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent.parent))
from shared.config import get_obsidian_vault_path

PROPOSED_TAXONOMY = [
    "00_Inbox",
    "01_Sources",
    "02_Concepts",
    "03_Projects/Presentations",
    "04_Frameworks",
    "05_Maps",
]


def iter_markdown_notes(vault: Path) -> list[Path]:
    """Yield markdown notes inside vault while skipping hidden dot-folders."""
    notes = []
    for p in sorted(vault.rglob("*.md")):
        if any(part.startswith(".") for part in p.relative_to(vault).parts[:-1]):
            continue
        notes.append(p)
    return notes


def cmd_inspect(vault_override: str | None) -> int:
    vault, status = get_obsidian_vault_path(vault_override)
    print(f"Obsidian Status: {status}")
    if not vault:
        print("Action: Configure OBSIDIAN_VAULT_PATH in .env (separate from presentation workspace).")
        return 0
    if not vault.is_dir():
        print(f"Target directory does not exist: {vault}")
        return 1
    notes = iter_markdown_notes(vault)
    top_dirs = sorted(d.name for d in vault.iterdir() if d.is_dir() and not d.name.startswith("."))
    print(f"Vault Path : {vault}")
    print(f"Top Folders: {top_dirs or '(empty vault)'}")
    print(f"Notes Count: {len(notes)}")
    if not top_dirs and not notes:
        print("Vault is empty. Proposed taxonomy:")
        for folder in PROPOSED_TAXONOMY:
            print(f"  - {folder}/")
    return 0


def cmd_search(query: str, vault_override: str | None, limit: int) -> int:
    vault, status = get_obsidian_vault_path(vault_override)
    if not vault or not vault.is_dir():
        print(f"Vault unavailable for search ({status}). Skipping Obsidian lookup cleanly.")
        return 0
    terms = [t.lower() for t in query.split() if len(t) > 1]
    if not terms:
        print("Error: provide search query terms.", file=sys.stderr)
        return 2

    hits = []
    for note in iter_markdown_notes(vault):
        text = note.read_text(encoding="utf-8-sig", errors="replace")
        low = (note.stem + "\n" + text).lower()
        score = sum(low.count(t) for t in terms)
        if score > 0:
            hits.append((score, note.relative_to(vault).as_posix(), text))

    hits.sort(key=lambda item: (-item[0], item[1]))
    print(f"Found {len(hits)} matching note(s) in {vault}:")
    for score, rel, text in hits[:limit]:
        snippet = " ".join(line.strip() for line in text.splitlines()[:6] if line.strip())[:160]
        print(f"  [{score}] {rel} :: {snippet}")
    return 0


def cmd_sync(staged_dir: Path, log_path: Path, vault_override: str | None, approve: bool) -> int:
    if not staged_dir.is_dir():
        print(f"Error: staged notes folder missing: {staged_dir}", file=sys.stderr)
        return 2

    staged_files = [
        p for p in sorted(staged_dir.rglob("*.md")) if p.name != ".gitkeep"
    ]
    vault, status = get_obsidian_vault_path(vault_override)
    timestamp = datetime.now().strftime("%Y-%m-%d %H:%M:%S")
    log_lines = [
        f"# Obsidian Sync Log",
        "",
        f"- **Timestamp:** `{timestamp}`",
        f"- **Staged Source:** `{staged_dir}` ({len(staged_files)} note(s))",
        f"- **Vault Resolution:** `{vault}` ({status})",
    ]

    if not vault or not vault.is_dir() or not approve:
        mode = "DRY_RUN / STAGED_ONLY"
        reason = "missing --approve flag" if vault and vault.is_dir() else status
        log_lines += [f"- **Mode:** `{mode}` ({reason})", "", "## Planned Additive Operations", ""]
        for src in staged_files:
            rel = src.relative_to(staged_dir).as_posix()
            log_lines.append(f"- `STAGED`: `{rel}` -> target `{vault / rel if vault else '<OBSIDIAN_VAULT_PATH>/' + rel}`")
        log_path.parent.mkdir(parents=True, exist_ok=True)
        log_path.write_text("\n".join(log_lines) + "\n", encoding="utf-8", newline="\n")
        print(f"{mode}: wrote {log_path} without modifying external vaults.")
        return 0

    log_lines += ["- **Mode:** `APPROVED_ADDITIVE_SYNC`", "", "## Operations Applied", ""]
    for src in staged_files:
        rel = src.relative_to(staged_dir)
        dest = vault / rel
        dest.parent.mkdir(parents=True, exist_ok=True)
        payload = src.read_text(encoding="utf-8-sig")
        if not dest.exists():
            dest.write_text(payload, encoding="utf-8", newline="\n")
            action = "CREATED"
        else:
            existing = dest.read_text(encoding="utf-8-sig")
            if payload.strip() in existing:
                action = "SKIPPED_IDENTICAL"
            else:
                addition = f"\n\n## Updates ({datetime.now().strftime('%Y-%m-%d')})\n\n" + payload.strip() + "\n"
                dest.write_text(existing.rstrip() + addition, encoding="utf-8", newline="\n")
                action = "APPENDED_ADDITIVE"
        log_lines.append(f"- `{action}`: `{rel.as_posix()}` -> `{dest}`")

    log_path.parent.mkdir(parents=True, exist_ok=True)
    log_path.write_text("\n".join(log_lines) + "\n", encoding="utf-8", newline="\n")
    print(f"Approved additive sync complete ({len(staged_files)} note(s)). Log: {log_path}")
    return 0


def main() -> int:
    parser = argparse.ArgumentParser(description="Safe Obsidian Second Brain discovery, search, and additive sync.")
    sub = parser.add_subparsers(dest="cmd", required=True)

    p_ins = sub.add_parser("inspect", help="Inspect OBSIDIAN_VAULT_PATH safely.")
    p_ins.add_argument("--vault", default=None, help="Optional vault path override.")

    p_src = sub.add_parser("search", help="Search existing notes in configured vault.")
    p_src.add_argument("--query", required=True, help="Search keywords.")
    p_src.add_argument("--vault", default=None, help="Optional vault path override.")
    p_src.add_argument("--limit", type=int, default=10, help="Maximum matching notes to print.")

    p_syn = sub.add_parser("sync", help="Stage or apply additive-only notes to configured vault.")
    p_syn.add_argument("--staged", required=True, help="Directory of staged .md notes.")
    p_syn.add_argument("--log", required=True, help="Output sync_log.md path.")
    p_syn.add_argument("--vault", default=None, help="Optional vault path override.")
    p_syn.add_argument("--approve", action="store_true", help="Explicitly authorize writing additive notes to vault.")

    args = parser.parse_args()
    if args.cmd == "inspect":
        return cmd_inspect(args.vault)
    if args.cmd == "search":
        return cmd_search(args.query, args.vault, args.limit)
    return cmd_sync(Path(args.staged), Path(args.log), args.vault, args.approve)


if __name__ == "__main__":
    raise SystemExit(main())
