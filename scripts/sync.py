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
