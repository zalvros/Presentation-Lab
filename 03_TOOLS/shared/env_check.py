#!/usr/bin/env python3
"""Verify Python, Node.js, rendering binaries, and Obsidian configuration.

Usage:
    python 03_TOOLS/shared/env_check.py [--json] [--check-com]
"""

from __future__ import annotations

import argparse
import importlib.util
import json
import subprocess
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent.parent))
from shared.config import TOOLS_ROOT, WORKSPACE_ROOT, find_chrome, find_libreoffice, get_obsidian_vault_path

REQUIRED_PY_MODULES = [
    "pptx",
    "pymupdf",
    "pypdf",
    "docx",
    "openpyxl",
    "PIL",
    "defusedxml",
    "lxml",
    "yaml",
]


def check_node_packages() -> dict[str, bool]:
    """Check required Node packages under 03_TOOLS/node_modules."""
    nm = TOOLS_ROOT / "node_modules"
    return {
        pkg: (nm / pkg).is_dir()
        for pkg in ("pptxgenjs", "react", "react-dom", "react-icons", "sharp")
    }


def check_powerpoint_com() -> dict[str, str | bool]:
    """Test whether Microsoft PowerPoint COM automation can instantiate."""
    if sys.platform != "win32":
        return {"available": False, "detail": "Not Windows"}
    try:
        import win32com.client  # type: ignore

        app = win32com.client.DispatchEx("PowerPoint.Application")
        ver = str(app.Version)
        app.Quit()
        return {"available": True, "detail": f"PowerPoint COM v{ver}"}
    except Exception as exc:
        return {"available": False, "detail": str(exc)}


def main() -> int:
    parser = argparse.ArgumentParser(description="Audit workspace runtime dependencies.")
    parser.add_argument("--json", action="store_true", help="Emit JSON output.")
    parser.add_argument("--check-com", action="store_true", help="Actively test PowerPoint COM launch.")
    args = parser.parse_args()

    py_mods = {m: importlib.util.find_spec(m) is not None for m in REQUIRED_PY_MODULES}
    node_pkgs = check_node_packages()
    chrome = find_chrome()
    soffice = find_libreoffice()
    vault_path, vault_status = get_obsidian_vault_path()
    powerpoint_exe = Path(r"C:\Program Files\Microsoft Office\root\Office16\POWERPNT.EXE").is_file()

    node_ver = None
    try:
        res = subprocess.run(["node", "--version"], capture_output=True, text=True, timeout=5)
        if res.returncode == 0:
            node_ver = res.stdout.strip()
    except Exception:
        pass

    report = {
        "workspace_root": str(WORKSPACE_ROOT),
        "python_executable": sys.executable,
        "python_version": sys.version.split()[0],
        "python_modules": py_mods,
        "node_version": node_ver,
        "node_modules": node_pkgs,
        "chrome_binary": str(chrome) if chrome else None,
        "powerpoint_exe_present": powerpoint_exe,
        "libreoffice_binary": soffice,
        "obsidian_vault": str(vault_path) if vault_path else None,
        "obsidian_status": vault_status,
    }
    if args.check_com:
        report["powerpoint_com"] = check_powerpoint_com()

    if args.json:
        print(json.dumps(report, indent=2))
    else:
        print(f"Workspace : {report['workspace_root']}")
        print(f"Python    : {report['python_version']} ({report['python_executable']})")
        missing_py = [k for k, v in py_mods.items() if not v]
        print(f"Py Modules: {'ALL OK' if not missing_py else 'MISSING ' + ', '.join(missing_py)}")
        print(f"Node.js   : {node_ver or 'NOT FOUND'}")
        missing_js = [k for k, v in node_pkgs.items() if not v]
        print(f"Node Pkgs : {'ALL OK' if not missing_js else 'MISSING ' + ', '.join(missing_js)}")
        print(f"Chrome    : {report['chrome_binary'] or 'NOT FOUND'}")
        print(f"PowerPoint: {'Installed' if powerpoint_exe else 'NOT FOUND'}")
        print(f"LibreOffice: {soffice or 'Not installed (PowerPoint COM primary on Windows)'}")
        print(f"Obsidian  : {report['obsidian_status']}")
        if "powerpoint_com" in report:
            print(f"PPT COM   : {report['powerpoint_com']['detail']}")

    ok = all(py_mods.values()) and all(node_pkgs.values()) and bool(node_ver)
    return 0 if ok else 1


if __name__ == "__main__":
    raise SystemExit(main())
