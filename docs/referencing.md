# Referencing the skills hub from other projects

This repo (`skills`) is the single source of truth for all agent skills. Other
projects and tool workspaces should **reference** it rather than copy it, so a
single `git pull` here updates every consumer.

Two supported approaches:

## 1. Symlinks (recommended for a single machine)

Simplest option. Point the location where a tool expects skills at this repo.

```bash
# Example: make the skills available inside an ACE Toolkit workspace
ln -s /home/<you>/dev/skills \
      /path/to/tool-workspace/.github/skills

# Or a specific collection only
ln -s /home/<you>/dev/skills/skills/ace-flowpilot \
      /path/to/tool-workspace/.bob/skills/ace-flowpilot
```

Pros:
- Zero maintenance; edits and `git pull` in this repo are instantly visible
  everywhere.
- Works with any tool that reads skill directories.

Cons:
- Local to one machine. A fresh clone of the consuming project on another
  machine will not have the skills until the symlink is recreated.
- Some tools may not follow symlinks; test if a tool fails to discover skills.

## 2. Git submodules (for portability across clones/machines)

Register this repo as a submodule inside the consuming project:

```bash
cd /path/to/consuming-project
git submodule add <url-of-this-skills-repo> .skills
git commit -m "Add skills hub as submodule"
```

Consumers then reference `.skills/skills.md` (or symlink `.skills` into the
location their tool expects).

Updating after changes here:

```bash
cd /path/to/consuming-project
git submodule update --remote .skills   # pull latest skills
git add .skills && git commit -m "Update skills"
```

Pros:
- Portable: cloning the consuming project (with `--recurse-submodules`) brings
  the skills along.
- Version pinning: each consuming project can pin the skills version it needs.

Cons:
- Submodule updates are a two-step process (update here, then bump the pin in
  each consumer) and are a common source of confusion.

## Recommendation

Use **symlinks** on the local machine where the tools run. Document the
submodule approach here for anyone consuming the skills from a different
machine or CI environment.

## Adding a new skill collection

1. Create `skills/<collection>/` with its own `SKILL.md` entry point.
2. Create `skills/<collection>-skills.md` mirroring/pointing to that entry
   point (see `ace-flowpilot-skills.md` for the pattern).
3. Add a row to the table in the root [`skills.md`](../skills.md).