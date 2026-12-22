---
type: spec
status: accepted
implementation: in-progress
updated: 2026-12-22
---

# Skills Hub — Specification & Task List

## 1. Overview

This repository (`~/dev/skills`, remote `phil2930/skills`) is the **single source of truth** for all agent skills on this machine. 

Rather than maintaining symlinks or git submodules across projects, this repository uses a **manifest-driven sync script** (`scripts/sync.py`). Running `./scripts/sync.py` copies canonical skill collections directly into consuming repositories (`homelab-iac`, `ACET13/workspace`) and global agent directories (`~/.agents/skills/`), prepending a read-only warning banner to copied Markdown files to prevent accidental downstream edits.

### Core Principles
* **Single Source of Truth:** All skill edits happen exclusively inside `~/dev/skills/skills/`.
* **Zero Downstream Magic:** Consuming repositories commit standard, plain-text Markdown files. Any machine, OS, container, or CI pipeline cloning a consumer repo gets the skills automatically without needing symlink resolution or `--recurse-submodules`.
* **Declarative Routing:** `manifest.json` defines every consumer path and which collections (or flattened sub-skills) it receives.

## 2. Design Decisions

* **Distribution Mechanism:** Replace all consumer symlinks with deterministic directory copies managed by `scripts/sync.py` and `manifest.json`.
* **Entry File Consolidation:** Retire top-level `skills/<collection>-skills.md` wrapper files. Each collection directory (`skills/<collection>/`) uses its internal `SKILL.md` as its sole entry point.
* **Shared Guidance:** Shared guidance lives inside `skills/ace-flowpilot/skills/shared/` and is distributed via `flatten_subskills` where required.
* **Automation:** Local `post-commit` and `post-merge` git hooks in `~/dev/skills` run `./scripts/sync.py` automatically whenever changes are committed or pulled.

## 3. Target Layout

```text
~/dev/skills/
├── manifest.json                  <- Consumer mapping & sync configuration
├── skills.md                      <- Router (start here)
├── scripts/
│   └── sync.py                    <- Sync engine (Python 3 stdlib, zero deps)
├── skills/
│   ├── ace-flowpilot/             <- Collection + SKILL.md + skills/
│   ├── ace-ops/                   <- Collection + SKILL.md
│   ├── proxmox-terraform/         <- Collection + SKILL.md
│   └── concise-mode/              <- Collection + SKILL.md
└── docs/
    ├── referencing.md             <- Sync workflow & consumer setup
    └── skills-hub-spec.md         <- This spec
```

### Consumer Mappings (`manifest.json`)

| Consumer | Target Path | Synced Collections |
| --- | --- | --- |
| `homelab-iac` | `~/dev/homelab-iac/.github/skills` | `ace-ops`, `proxmox-terraform`, `concise-mode` |
| `ace-toolkit-github` | `~/IBM/ACET13/workspace/.github/skills` | `ace-flowpilot` |
| `ace-toolkit-bob` | `~/IBM/ACET13/workspace/.bob/skills` | `ace-flowpilot` |
| `user-global-agents` | `~/.agents/skills` | `ace-ops`, `proxmox-terraform`, `concise-mode` + flattened `ace-flowpilot/skills/*` |

## 4. Configuration & Sync Engine

### `manifest.json`
```json
{
  "banner": "<!-- AUTO-GENERATED FROM ~/dev/skills. DO NOT EDIT DIRECTLY. -->\n\n",
  "consumers": [
    {
      "name": "homelab-iac",
      "base_path": "~/dev/homelab-iac/.github/skills",
      "collections": [
        "ace-ops",
        "proxmox-terraform",
        "concise-mode"
      ],
      "flatten_subskills": []
    },
    {
      "name": "ace-toolkit-github",
      "base_path": "~/IBM/ACET13/workspace/.github/skills",
      "collections": [
        "ace-flowpilot"
      ],
      "flatten_subskills": []
    },
    {
      "name": "ace-toolkit-bob",
      "base_path": "~/IBM/ACET13/workspace/.bob/skills",
      "collections": [
        "ace-flowpilot"
      ],
      "flatten_subskills": []
    },
    {
      "name": "user-global-agents",
      "base_path": "~/.agents/skills",
      "collections": [
        "ace-ops",
        "proxmox-terraform",
        "concise-mode"
      ],
      "flatten_subskills": [
        "ace-flowpilot"
      ]
    }
  ]
}
```

### `scripts/sync.py`
```python
#!/usr/bin/env python3
"""
Syncs skill collections from ~/dev/skills to consuming repositories and
directories defined in manifest.json.
"""

import json
import os
import shutil
from pathlib import Path

HUB_ROOT = Path(__file__).resolve().parent.parent
MANIFEST_PATH = HUB_ROOT / "manifest.json"
SKILLS_SRC = HUB_ROOT / "skills"


def inject_banner(content: str, banner: str) -> str:
    """Inserts the read-only banner after YAML frontmatter (if present), else at top."""
    if content.startswith("---\n"):
        parts = content.split("---\n", 2)
        if len(parts) == 3:
            return f"---\n{parts[1]}---\n{banner}{parts[2]}"
    return f"{banner}{content}"


def copy_tree_with_banner(src: Path, dst: Path, banner: str) -> None:
    """Replaces dst (whether symlink or directory) with a fresh copy of src."""
    if dst.is_symlink() or dst.is_file():
        dst.unlink()
    elif dst.exists():
        shutil.rmtree(dst)

    dst.mkdir(parents=True, exist_ok=True)

    for root, dirs, files in os.walk(src):
        rel_root = Path(root).relative_to(src)
        target_dir = dst / rel_root
        target_dir.mkdir(parents=True, exist_ok=True)

        for file in files:
            src_file = Path(root) / file
            dst_file = target_dir / file

            if src_file.suffix.lower() == ".md":
                text = src_file.read_text(encoding="utf-8")
                dst_file.write_text(inject_banner(text, banner), encoding="utf-8")
            else:
                shutil.copy2(src_file, dst_file)


def main() -> None:
    if not MANIFEST_PATH.exists():
        raise FileNotFoundError(f"Manifest not found at {MANIFEST_PATH}")

    manifest = json.loads(MANIFEST_PATH.read_text(encoding="utf-8"))
    banner = manifest.get("banner", "")

    for consumer in manifest.get("consumers", []):
        name = consumer["name"]
        base_path = Path(os.path.expanduser(consumer["base_path"]))
        print(f"Syncing consumer: {name} -> {base_path}")
        base_path.mkdir(parents=True, exist_ok=True)

        for col in consumer.get("collections", []):
            src_col = SKILLS_SRC / col
            if not src_col.exists():
                print(f"  [WARN] Collection not found: {src_col}")
                continue
            dst_col = base_path / col
            copy_tree_with_banner(src_col, dst_col, banner)
            print(f"  [OK] Collection: {col}")

        for col in consumer.get("flatten_subskills", []):
            subskills_dir = SKILLS_SRC / col / "skills"
            if not subskills_dir.exists():
                print(f"  [WARN] Sub-skills dir not found: {subskills_dir}")
                continue
            for item in sorted(subskills_dir.iterdir()):
                if item.is_dir():
                    dst_item = base_path / item.name
                    copy_tree_with_banner(item, dst_item, banner)
                    print(f"  [OK] Flattened sub-skill: {item.name}")

    print("\nSync complete.")


if __name__ == "__main__":
    main()
```

## 5. Task List

- [x] **Create remote & migrate collections** — completed in initial setup (`phil2930/skills`).
- [ ] **Create `manifest.json` and `scripts/sync.py`** — add the manifest and executable sync engine to `~/dev/skills`.
- [ ] **Consolidate entry files & retire `docs/symlinks.md`** — ensure each collection has a `SKILL.md` entry point, remove `skills/*-skills.md` wrappers, update `skills.md` router links, and remove `docs/symlinks.md`.
- [ ] **Cut over `homelab-iac` from symlinks to synced copies** — run `./scripts/sync.py` (automatically replaces the 3 symlinks with real directories) and commit the real files to `homelab-iac`.
- [ ] **Cut over ACE Toolkit workspace & `~/.agents/skills/`** — verify `./scripts/sync.py` replaced symlinks in `.github/skills/`, `.bob/skills/`, and `~/.agents/skills/` with real copies; remove `.bob/skills/ace-flowpilot.toolkit-backup/` once confirmed.
- [ ] **Install git hooks & update `docs/referencing.md`** — add `post-commit` and `post-merge` hooks to run `./scripts/sync.py` automatically; replace submodule instructions in `docs/referencing.md` with the sync workflow.
- [ ] **Verify discovery in real environment** — confirm VS Code / Copilot / Bob load all synced skills cleanly, then set `implementation: verified` in frontmatter.

### Backout Tasks
- [ ] **Restore symlinks** — run `ln -sfn` from the prior symlink layout if directory copies cause any unexpected tool behavior.
