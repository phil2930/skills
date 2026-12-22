# Skill Symlinks Registry

Every symlink that exposes this repo's skills to a consumer. This file is the
record of truth for link state: when a link is created, moved, or removed,
update this file in the same commit. See
[`docs/skills-hub-spec.md`](skills-hub-spec.md) for the plan and
[`docs/referencing.md`](referencing.md) for the rationale.

Legend: **hub** = target is inside this repo (`~/dev/skills`). All links
should point at the hub — it is the single source of truth. The previous
Toolkit copy is kept at `~/IBM/ACET13/workspace/.bob/skills/ace-flowpilot.toolkit-backup/`
for backout only (see spec backout tasks).

## Current links (verified 2026-12-22)

### ACE Toolkit workspace — `.github/skills/` and `.bob/skills/`

| Link | Target | Status |
| --- | --- | --- |
| `~/IBM/ACET13/workspace/.github/skills/ace-flowpilot` | `~/dev/skills/skills/ace-flowpilot` | hub ✅ |
| `~/IBM/ACET13/workspace/.bob/skills/ace-flowpilot` | `~/dev/skills/skills/ace-flowpilot` | hub ✅ (previous Toolkit copy kept at `ace-flowpilot.toolkit-backup/`) |

### User-level — `~/.agents/skills/`

| Link | Target | Status |
| --- | --- | --- |
| `~/.agents/skills/ace-message-flow` | `~/dev/skills/skills/ace-flowpilot/skills/ace-message-flow` | hub ✅ |
| `~/.agents/skills/ace-esql` | `~/dev/skills/skills/ace-flowpilot/skills/ace-esql` | hub ✅ |
| `~/.agents/skills/ace-project-setup` | `~/dev/skills/skills/ace-flowpilot/skills/ace-project-setup` | hub ✅ |
| `~/.agents/skills/ace-java-compute` | `~/dev/skills/skills/ace-flowpilot/skills/ace-java-compute` | hub ✅ |
| `~/.agents/skills/ace-connector-flows` | `~/dev/skills/skills/ace-flowpilot/skills/ace-connector-flows` | hub ✅ |
| `~/.agents/skills/ace-subflow` | `~/dev/skills/skills/ace-flowpilot/skills/ace-subflow` | hub ✅ |
| `~/.agents/skills/shared` | `~/dev/skills/skills/ace-flowpilot/skills/shared` | hub ✅ |
| `~/.agents/skills/ace-ops` | `~/dev/skills/skills/ace-ops` | hub ✅ |
| `~/.agents/skills/proxmox-terraform` | `~/dev/skills/skills/proxmox-terraform` | hub ✅ |
| `~/.agents/skills/concise-mode` | `~/dev/skills/skills/concise-mode` | hub ✅ |

### homelab-iac — `.github/skills/`

| Link | Target | Status |
| --- | --- | --- |
| `~/dev/homelab-iac/.github/skills/ace-ops` | `~/dev/skills/skills/ace-ops` | hub ✅ |
| `~/dev/homelab-iac/.github/skills/proxmox-terraform` | `~/dev/skills/skills/proxmox-terraform` | hub ✅ |
| `~/dev/homelab-iac/.github/skills/concise-mode` | `~/dev/skills/skills/concise-mode` | hub ✅ |

## Maintenance

- Create links with `ln -sfn <target> <link>` so re-running is idempotent.
- After any change, re-verify with:

  ```bash
  find ~/dev/homelab-iac/.github/skills ~/IBM/ACET13/workspace/.github/skills \
       ~/IBM/ACET13/workspace/.bob/skills ~/.agents/skills \
       -maxdepth 2 -type l -printf '%p -> %l\n'
  ```

- A link whose target does not exist is broken — fix or remove it and update
  this file.