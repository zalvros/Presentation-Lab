#!/usr/bin/env python3
"""Inspect a presentation project's on-disk stage completion and resume point.

Usage:
    python 03_TOOLS/shared/project_status.py 04_PROJECTS/<slug> [--write] [--json]
"""

from __future__ import annotations

import argparse
import json
import re
import sys
from datetime import datetime
from pathlib import Path

STAGES_11 = [
    ("00_BRIEF", ["presentation_brief.md"], None),
    ("01_SOURCE_INGESTION", ["source_inventory.md"], None),
    ("02_RESEARCH", ["research_dossier.md", "claim_ledger.md"], None),
    ("03_SYNTHESIS", ["synthesis_argument.md", "narrative_outline.md"], None),
    ("04_STORYBOARD", ["storyboard.md", "ghost_deck_check.md"], "gate_a_storyboard"),
    ("05_CREATIVE_DIRECTION", ["creative-direction.md", "decision_record.md"], "gate_b1_creative_direction"),
    ("06_VISUAL_DIRECTION", ["design_direction.md", "tokens.json", "tokens.css"], "gate_b2_visual_direction"),
    ("07_BUILD", ["draft_deck.pptx", "speaker_notes.md"], None),
    ("08_QUALITY_ASSURANCE", ["qa_report.md", "contact_sheet.jpg", "check.md"], None),
    ("09_DELIVERY", ["qa_report.md", "storyboard.md", "source_ledger.md"], None),
    ("10_OBSIDIAN_SYNC", ["knowledge_capture_plan.md", "sync_log.md"], "gate_c_obsidian_sync"),
]

STAGES_10_LEGACY = [
    ("00_BRIEF", ["presentation_brief.md"], None),
    ("01_SOURCE_INGESTION", ["source_inventory.md"], None),
    ("02_RESEARCH", ["research_dossier.md", "claim_ledger.md"], None),
    ("03_SYNTHESIS", ["synthesis_argument.md", "narrative_outline.md"], None),
    ("04_STORYBOARD", ["storyboard.md", "ghost_deck_check.md"], "gate_a_storyboard"),
    ("05_VISUAL_DIRECTION", ["design_direction.md", "tokens.json", "tokens.css"], "gate_b_visual_direction"),
    ("06_BUILD", ["draft_deck.pptx", "speaker_notes.md"], None),
    ("07_QUALITY_ASSURANCE", ["qa_report.md", "contact_sheet.jpg", "check.md"], None),
    ("08_DELIVERY", ["qa_report.md", "storyboard.md", "source_ledger.md"], None),
    ("09_OBSIDIAN_SYNC", ["knowledge_capture_plan.md", "sync_log.md"], "gate_c_obsidian_sync"),
]


def parse_frontmatter(text: str) -> dict[str, str]:
    """Extract simple key: value YAML frontmatter fields."""
    if not text.startswith("---"):
        return {}
    end = text.find("\n---", 3)
    if end == -1:
        return {}
    fm: dict[str, str] = {}
    for line in text[3:end].splitlines():
        if ":" in line and not line.lstrip().startswith("#"):
            k, v = line.split(":", 1)
            fm[k.strip()] = v.strip().strip('"').strip("'")
    return fm


def real_output_files(output_dir: Path) -> list[str]:
    """List non-placeholder artifacts inside output/."""
    if not output_dir.is_dir():
        return []
    items = []
    for p in sorted(output_dir.rglob("*")):
        if p.is_file() and p.name != ".gitkeep":
            items.append(p.relative_to(output_dir).as_posix())
    return items


def check_verdict(output_dir: Path) -> str:
    """Read first line of output/check.md if present."""
    chk = output_dir / "check.md"
    if not chk.is_file():
        return "none"
    first = chk.read_text(encoding="utf-8-sig", errors="replace").splitlines()
    return first[0].strip() if first else "empty"


def inspect_project(project_dir: Path) -> dict:
    """Evaluate all 10 stages and determine the resume stage."""
    status_file = project_dir / "STATUS.md"
    fm = parse_frontmatter(status_file.read_text(encoding="utf-8-sig")) if status_file.is_file() else {}
    stage_rows = []
    resume_stage = "COMPLETE"

    stages = STAGES_11 if (project_dir / "05_CREATIVE_DIRECTION").is_dir() else STAGES_10_LEGACY
    for stage_name, expected, gate_key in stages:
        out_dir = project_dir / stage_name / "output"
        files = real_output_files(out_dir)
        missing = [f for f in expected if not (out_dir / f).is_file()]
        verdict = check_verdict(out_dir)
        gate_state = fm.get(gate_key, "n/a") if gate_key else "n/a"

        if verdict.lower().startswith("fail"):
            state = "failed"
        elif files and not missing and (verdict == "none" or verdict.lower().startswith("pass")):
            if gate_key and gate_state not in ("approved", "auto-approved", "staged-only"):
                state = "awaiting_gate"
            else:
                state = "done"
        elif files:
            state = "in_progress"
        else:
            state = "pending"

        if resume_stage == "COMPLETE" and state != "done":
            resume_stage = stage_name

        stage_rows.append(
            {
                "stage": stage_name,
                "status": state,
                "output_count": len(files),
                "missing_expected": missing,
                "check_verdict": verdict,
                "gate_state": gate_state,
            }
        )

    return {
        "project_dir": str(project_dir),
        "project_slug": fm.get("project_slug", project_dir.name),
        "resume_stage": resume_stage,
        "stages": stage_rows,
    }


def write_status_md(project_dir: Path, summary: dict) -> None:
    """Update STATUS.md stage table while preserving gate frontmatter."""
    status_path = project_dir / "STATUS.md"
    existing = status_path.read_text(encoding="utf-8-sig") if status_path.is_file() else ""
    fm = parse_frontmatter(existing)
    title_match = re.search(r"^# (.+)$", existing, re.M)
    heading = title_match.group(1) if title_match else f"Project Status: {project_dir.name}"

    fm["project_slug"] = summary["project_slug"]
    fm["current_stage"] = summary["resume_stage"]
    fm["overall_status"] = "completed" if summary["resume_stage"] == "COMPLETE" else "active"
    fm["last_updated"] = datetime.now().strftime("%Y-%m-%d %H:%M")

    lines = ["---"]
    for k, v in fm.items():
        lines.append(f'{k}: "{v}"')
    lines += [
        "---",
        "",
        f"# {heading}",
        "",
        "## Stage Progress",
        "",
        "| Stage | Status | Output Present | Check Verdict | Notes |",
        "|---|---|---|---|---|",
    ]
    for row in summary["stages"]:
        out_present = f"yes ({row['output_count']} files)" if row["output_count"] else "no"
        note = ""
        if row["gate_state"] != "n/a":
            note = f"gate: {row['gate_state']}"
        elif row["missing_expected"] and row["status"] != "pending":
            note = "missing: " + ", ".join(row["missing_expected"])
        lines.append(
            f"| `{row['stage']}` | {row['status']} | {out_present} | {row['check_verdict']} | {note} |"
        )
    lines += [
        "",
        "## How to Resume",
        "",
        f"1. Next active stage: `{summary['resume_stage']}`.",
        "2. Open `<STAGE>/CONTEXT.md` and load only its listed `Inputs`.",
        "3. Execute stage contract and re-run `03_TOOLS/shared/project_status.py`.",
        "",
    ]
    status_path.write_text("\n".join(lines), encoding="utf-8", newline="\n")


def main() -> int:
    parser = argparse.ArgumentParser(description="Inspect and optionally update project STATUS.md.")
    parser.add_argument("project_dir", help="Path to 04_PROJECTS/<slug>")
    parser.add_argument("--write", action="store_true", help="Write updated stage progress into STATUS.md.")
    parser.add_argument("--json", action="store_true", help="Output JSON report.")
    args = parser.parse_args()

    project_dir = Path(args.project_dir).resolve()
    if not project_dir.is_dir():
        print(f"Error: project directory not found: {project_dir}", file=sys.stderr)
        return 1

    summary = inspect_project(project_dir)
    if args.write:
        write_status_md(project_dir, summary)

    if args.json:
        print(json.dumps(summary, indent=2))
    else:
        print(f"Project: {summary['project_slug']} | Resume Stage: {summary['resume_stage']}")
        for row in summary["stages"]:
            print(
                f"  {row['stage']:<20} {row['status']:<14} outputs={row['output_count']:<2} check={row['check_verdict']}"
            )
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
