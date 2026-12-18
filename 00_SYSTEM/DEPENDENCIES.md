---
title: Dependency Manifest & Installation Guide
layer: L1
role: dependencies
status: active
description: Runtime, Python, Node.js, and host binary dependencies with Windows rendering notes and clean-setup commands.
---

# Dependency Manifest & Installation Guide

## 1. Environment Strategy

The workspace uses **project-local isolated environments** so dependencies stay reproducible and do not pollute global Python or Node installations:
- **Python venv:** `.venv` (created via `uv` with Python 3.12)
- **Node modules:** `03_TOOLS/node_modules` (managed by `03_TOOLS/package.json`).

## 2. Python Dependencies (`03_TOOLS/pyproject.toml`)

| Package | Purpose |
|---|---|
| `python-pptx` | PPTX slide text extraction, shape bounds/overflow inspection, XML analysis |
| `pymupdf` (`fitz`) | High-speed PDF text/image extraction and fallback PDF page rasterization |
| `pypdf` | Lightweight fallback PDF text & metadata extraction |
| `python-docx` | DOCX extraction (paragraphs, headings, tables, metadata) |
| `openpyxl` | XLSX/XLSM workbook extraction (sheets, headers, tabular summaries) |
| `Pillow` | Contact sheet generation, image inspection, PNG/JPG resizing |
| `defusedxml` | Safe OOXML XML parsing (prevents XXE and namespace corruption) |
| `lxml` | XSD schema validation in Anthropic's `validate.py` |
| `pyyaml` | Strict YAML frontmatter and design-token parsing |
| `pywin32` | Windows COM automation for Microsoft PowerPoint (`POWERPNT.EXE`) |

### Clean Python Setup

```powershell
uv venv .venv --python 3.12
uv pip install --python .venv\Scripts\python.exe -r 03_TOOLS\requirements.txt
```

## 3. Node.js Dependencies (`03_TOOLS/package.json`)

| Package | Purpose |
|---|---|
| `pptxgenjs` | Programmatic editable `.pptx` creation (shapes, native charts, tables, notes, sections) |
| `react`, `react-dom`, `react-icons` | Vector icon rendering to SVG (for visual-narrative decks) |
| `sharp` | High-DPI PNG rasterization of SVG icons (≥ 256px) for `.pptx` insertion |

### Clean Node Setup

```powershell
npm --prefix 03_TOOLS install
```

## 4. External Binaries & Platform Fallbacks

| Capability | Primary on This Host | Cross-Platform Fallback | Notes |
|---|---|---|---|
| **PPTX -> PDF & Slide PNGs** | Microsoft PowerPoint 16.0 COM (`POWERPNT.EXE`) | LibreOffice `soffice` (`--headless --convert-to pdf`) + `pymupdf` / `pdftoppm` | PowerPoint COM requires `BypassSandbox: true` inside Antigravity CLI sandbox |
| **HTML Preview Screenshots** | Google Chrome (`chrome.exe --headless --screenshot`) | Edge (`msedge.exe`) or Playwright Chromium | Zero npm download required using installed Chrome |
| **Obsidian Vault Access** | Direct Markdown/YAML read/write + `Obsidian.com` CLI | Direct filesystem read/write when Obsidian Desktop is closed | Never mutate live vaults without `OBSIDIAN_VAULT_PATH` + approval |

## 5. Third-Party Upstream Repositories (`03_TOOLS/vendor/`)

| Folder | Upstream Source | Pinned Commit | License Note |
|---|---|---|---|
| `03_TOOLS/vendor/icm-architect` | `https://github.com/RinDig/icm-architect.git` | `8bc2f56` | MIT |
| `03_TOOLS/vendor/frontend-slides` | `https://github.com/zarazhangrui/frontend-slides.git` | `9906a34` | MIT |
| `03_TOOLS/vendor/ui-ux-pro-max-skill` | `https://github.com/nextlevelbuilder/ui-ux-pro-max-skill.git` | `b8120d2` | Check repo LICENSE |
| `03_TOOLS/vendor/anthropics-skills` | `https://github.com/anthropics/skills.git` | `c82f95b` | See `skills/pptx/LICENSE.txt` |
| `03_TOOLS/vendor/academic-pptx-skill` | `https://github.com/Gabberflast/academic-pptx-skill.git` | `9f2b703` | See repo `LICENSE` |
| `03_TOOLS/vendor/humanizer` | `https://github.com/blader/humanizer.git` | `a7d8ee0` | MIT |
| `03_TOOLS/vendor/antialgorithm` | `https://github.com/mankidev/antialgorithm.git` | `8e00a8e` | See repo `LICENSE` |
