"""Shared configuration and path resolution for Presentation Production System tools.

Inputs:
    Optional .env file at workspace root, environment variables, and CLI overrides.
Outputs:
    Resolved Path objects and runtime capability checks.
"""

from __future__ import annotations

import os
import shutil
from pathlib import Path

WORKSPACE_ROOT = Path(__file__).resolve().parent.parent.parent
TOOLS_ROOT = WORKSPACE_ROOT / "03_TOOLS"
SKILLS_ROOT = WORKSPACE_ROOT / ".agents" / "skills"
PROJECTS_ROOT = WORKSPACE_ROOT / "04_PROJECTS"
TEMPLATES_ROOT = WORKSPACE_ROOT / "01_TEMPLATES"
REFERENCE_ROOT = WORKSPACE_ROOT / "02_REFERENCE_LIBRARY"


def load_dotenv(env_path: Path | None = None) -> dict[str, str]:
    """Parse key=value pairs from .env without mutating external environment blindly."""
    path = env_path or (WORKSPACE_ROOT / ".env")
    values: dict[str, str] = {}
    if not path.is_file():
        return values
    for raw_line in path.read_text(encoding="utf-8-sig", errors="replace").splitlines():
        line = raw_line.strip()
        if not line or line.startswith("#") or "=" not in line:
            continue
        key, val = line.split("=", 1)
        key = key.strip()
        val = val.strip().strip('"').strip("'")
        if key:
            values[key] = val
    return values


def get_setting(key: str, default: str = "") -> str:
    """Resolve configuration from process environment first, then .env file."""
    if os.environ.get(key):
        return os.environ[key].strip()
    dotenv = load_dotenv()
    return dotenv.get(key, default).strip()


def get_obsidian_vault_path(cli_override: str | None = None) -> tuple[Path | None, str]:
    """Resolve external Obsidian vault path safely.

    Returns:
        (resolved_path_or_none, status_reason)
    Never returns WORKSPACE_ROOT itself so presentation workspace and vault stay separate.
    """
    raw = (cli_override or "").strip() or get_setting("OBSIDIAN_VAULT_PATH")
    if not raw:
        return None, "OBSIDIAN_VAULT_PATH is unset"
    candidate = Path(raw).expanduser().resolve()
    if candidate == WORKSPACE_ROOT.resolve():
        return None, f"Refused: OBSIDIAN_VAULT_PATH ({candidate}) matches presentation workspace root"
    if not candidate.exists():
        return candidate, f"Configured path does not exist yet: {candidate}"
    return candidate, "configured"


def find_chrome() -> Path | None:
    """Locate Chrome or Edge executable for headless HTML rendering."""
    candidates = [
        Path(r"C:\Program Files\Google\Chrome\Application\chrome.exe"),
        Path(r"C:\Program Files (x86)\Google\Chrome\Application\chrome.exe"),
        Path(r"C:\Program Files (x86)\Microsoft\Edge\Application\msedge.exe"),
        Path(r"C:\Program Files\Microsoft\Edge\Application\msedge.exe"),
    ]
    for path in candidates:
        if path.is_file():
            return path
    for name in ("google-chrome", "chromium", "chrome", "msedge"):
        found = shutil.which(name)
        if found:
            return Path(found)
    return None


def find_libreoffice() -> str | None:
    """Locate soffice binary if installed."""
    for candidate in (
        shutil.which("soffice"),
        shutil.which("libreoffice"),
        r"C:\Program Files\LibreOffice\program\soffice.exe",
    ):
        if candidate and Path(candidate).is_file():
            return str(candidate)
    return None
