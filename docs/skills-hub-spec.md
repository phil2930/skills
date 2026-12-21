---
type: spec
status: accepted
implementation: in-progress
updated: 2026-12-21
---

# Skills Hub — Specification & Task List

## 1. Overview

This repository (`~/dev/skills`) is the **single source of truth** for all agent
skills on this machine. Other projects (homelab-iac, the ACE Toolkit workspace,
`~/.agents/skills/`) **reference** it rather than copy it, so one `git pull`
here updates every consumer.

The hub is managed from this repo: specs, task lists, and implementation all
live here. Consuming projects only hold links (symlinks or a submodule pin) and
never edit skill content in place.

Current state (2026-12-21):

- Router: [`skills.md`](../skills.md) — one row per area, pointing at a
  per-area entry file.
- One collection: `skills/ace-flowpilot/` (6 ACE skills + `skills/shared/`),
  with entry file `skills/ace-flowpilot-skills.md`.
- No git remote yet — the repo is local-only.
- Consumers already exist, but inconsistently:
  - `~/IBM/ACET13/workspace/.github/skills/ace-flowpilot` → symlink to this
    repo (created 2026-12-21).
  - `~/.agents/skills/ace-*` and `shared` → symlinks into the Toolkit's
    `.bob/skills/ace-flowpilot/` copy, **not** this repo. The two copies have
    already drifted (3 files differ: `ace-versions.md`, `review-checklist.md`,
    `test-cases.md`).
  - `homelab-iac/.github/skills/` holds 3 tracked skill files
    (`ace`, `concise-mode`, `proxmox-terraform`) — plain copies, not links.
    The `ace` one is a deskmini operations skill, distinct from the
    `ace-flowpilot` Toolkit collection.

## 2. Design Decisions

- **Linking: both.** Symlinks are the primary mechanism on this machine
  (instant, zero maintenance). A git submodule is documented as the portable
  option for other machines/CI. See [`docs/referencing.md`](referencing.md).
- **Migration: all three** homelab-iac skills move into the hub as new
  collections; homelab-iac then references the hub instead of tracking copies.
- **Spec location: this repo.** `docs/skills-hub-spec.md` (this file) is the
  governing spec. homelab-iac keeps only a pointer (its `AGENTS.md` /
  `.github/copilot-instructions.md` mention the hub path).
- **Collection layout** follows the existing convention: one directory per
  collection under `skills/`, a `<collection>-skills.md` entry file at the
  `skills/` level, and a row in the root `skills.md` table. Shared guidance
  lives inside each collection's `skills/shared/`; do not duplicate content
  across collections — link instead.
- **Remote:** create a GitHub repo (`phil2930/skills`) and push, so the
  submodule option is real. Until then, symlinks use absolute local paths.

## 3. Target Layout

```
skills.md                          <- router (start here)
skills/
  ace-flowpilot-skills.md          <- per-area entry file
  ace-flowpilot/                   <- existing collection
  ace-ops-skills.md                <- NEW: deskmini ACE operations
  ace-ops/                         <- NEW: migrated from homelab-iac/.github/skills/ace
  proxmox-terraform-skills.md      <- NEW
  proxmox-terraform/               <- NEW: migrated from homelab-iac/.github/skills/proxmox-terraform
  concise-mode-skills.md           <- NEW
  concise-mode/                    <- NEW: migrated from homelab-iac/.github/skills/concise-mode
docs/
  referencing.md                   <- symlink + submodule guidance
  symlinks.md                      <- registry of every consumer symlink
  skills-hub-spec.md               <- this spec
```

Consumer links (all symlinks, `ln -sfn`):

| Consumer | Link | Target |
| --- | --- | --- |
| homelab-iac | `.github/skills/ace-ops` | `~/dev/skills/skills/ace-ops` |
| homelab-iac | `.github/skills/proxmox-terraform` | `~/dev/skills/skills/proxmox-terraform` |
| homelab-iac | `.github/skills/concise-mode` | `~/dev/skills/skills/concise-mode` |
| ACE Toolkit workspace | `.github/skills/ace-flowpilot` (exists) | `~/dev/skills/skills/ace-flowpilot` |
| ACE Toolkit workspace | `.bob/skills/ace-flowpilot` | `~/dev/skills/skills/ace-flowpilot` |
| User-level | `~/.agents/skills/<each skill>` | `~/dev/skills/skills/ace-flowpilot/skills/<skill>` and `~/dev/skills/skills/<collection>` |

## 4. Task List

- [x] **Create remote** — create GitHub repo `phil2930/skills`, add as `origin`, push `main`. (Unblocks the submodule option; symlinks work before this.)
- [x] **Migrate `ace` → `ace-ops`** — move `homelab-iac/.github/skills/ace/SKILL.md` to `skills/ace-ops/SKILL.md` (rename: it is deskmini operations, not Toolkit flows); create `skills/ace-ops-skills.md` entry file; add row to `skills.md`.
- [x] **Migrate `proxmox-terraform`** — move `homelab-iac/.github/skills/proxmox-terraform/SKILL.md` to `skills/proxmox-terraform/SKILL.md`; create `skills/proxmox-terraform-skills.md`; add row to `skills.md`.
- [x] **Migrate `concise-mode`** — move `homelab-iac/.github/skills/concise-mode/SKILL.md` to `skills/concise-mode/SKILL.md`; create `skills/concise-mode-skills.md`; add row to `skills.md`.
- [x] **Reconcile ace-flowpilot drift** — diff `~/IBM/ACET13/workspace/.bob/skills/ace-flowpilot/` against `skills/ace-flowpilot/`; port any newer content from the Toolkit copy into the hub (hub wins); then repoint `~/.agents/skills/ace-*` and `shared` symlinks from the Toolkit copy to the hub; record the repointed links in `docs/symlinks.md`.
- [x] **Link homelab-iac** — replace the 3 tracked files in `homelab-iac/.github/skills/` with symlinks to the hub collections; commit the link changes in homelab-iac; update `docs/ace-spec.md` `target_files` and any skill-path references; record the new links in `docs/symlinks.md`.
- [ ] **Link ACE Toolkit workspace** — repoint `.bob/skills/ace-flowpilot` to the hub (`.github/skills/ace-flowpilot` already points there); verify the Toolkit still discovers the skills; record the change in `docs/symlinks.md`.
- [ ] **Document submodule option** — add the submodule setup/update commands to `docs/referencing.md` using the real `phil2930/skills` URL; verify with a test clone (`git clone --recurse-submodules`).
- [ ] **Verify discovery** — confirm VS Code/Copilot discovers all collections via the symlinks (model picker / skill list), and that editing a skill in the hub is visible in every consumer without re-linking.
- [ ] **Verify in real environment** — user confirms skills load and work from homelab-iac and the Toolkit workspace; then set `implementation: verified` in frontmatter.

### Backout Tasks

- [ ] **Restore homelab-iac copies** — if a symlink breaks discovery, restore the 3 tracked `SKILL.md` files from git history in homelab-iac and remove the symlinks.
- [ ] **Restore Toolkit symlinks** — repoint `~/.agents/skills/ace-*` back to `~/IBM/ACET13/workspace/.bob/skills/ace-flowpilot/skills/` if the hub copy regresses.
- [ ] **Remove remote** — if the GitHub repo is unwanted, remove `origin` from this repo; symlinks are unaffected.