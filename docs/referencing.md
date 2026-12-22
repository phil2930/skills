# Referencing & Syncing Skills

## How Distribution Works

Consuming repositories do not use symlinks or git submodules. Instead, `scripts/sync.py` reads `manifest.json` and copies canonical skill directories directly into each consumer's target folder, injecting a read-only HTML comment banner (`<!-- AUTO-GENERATED FROM ~/dev/skills. DO NOT EDIT DIRECTLY. -->`) at the top of every Markdown file.

This ensures every consuming repository commits standard, portable files that work across all operating systems, containers, and CI environments without extra setup.

## Workflow for Updating Skills

1. **Edit in the hub:** Modify or add files under `~/dev/skills/skills/<collection>/`.
2. **Commit to the hub:**
   ```bash
   cd ~/dev/skills
   git add .
   git commit -m "feat(skills): update <collection>"
   git push origin main
   ```
   *(The local `post-commit` hook runs `./scripts/sync.py` automatically during this step.)*
3. **Commit in consuming repositories:** For git-tracked consumers like `homelab-iac`, review the updated files and commit them downstream:
   ```bash
   cd ~/dev/homelab-iac
   git add .github/skills
   git commit -m "chore(skills): sync updates from skills hub"
   git push origin main
   ```

## Adding a New Consumer or Collection

1. Add the collection directory under `~/dev/skills/skills/<new-collection>/` with a `SKILL.md` entry point.
2. Add a row to the root [`skills.md`](../skills.md) router table.
3. Add the consumer or collection name to `~/dev/skills/manifest.json`:
   * Use `"collections"` to copy `<collection>/` intact to `<base_path>/<collection>/`.
   * Use `"flatten_subskills"` to copy each subfolder inside `<collection>/skills/*` directly to `<base_path>/<subskill>/`.
4. Run `./scripts/sync.py` to propagate the changes immediately.
