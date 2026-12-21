# Skill Symlinks Registry

Every symlink that exposes this repo's skills to a consumer. This file is the
record of truth for link state: when a link is created, moved, or removed,
update this file in the same commit. See
[`docs/skills-hub-spec.md`](skills-hub-spec.md) for the plan and
[`docs/referencing.md`](referencing.md) for the rationale.

Legend: **hub** = target is inside this repo (`~/dev/skills`); **toolkit** =
target is the ACE Toolkit workspace copy (`~/IBM/ACET13/workspace/.bob/skills/ace-flowpilot`).
Links pointing at the toolkit copy are drift-prone — the hub is the source of
truth and those links should be repointed to the hub (see spec task
"Reconcile ace-flowpilot drift").

## Current links (verified 2026-12-21)

### ACE Toolkit workspace — `.github/skills/` and `.bob/skills/`

| Link | Target | Status |
| --- | --- | --- |
| `~/IBM/ACET13/workspace/.github/skills/ace-flowpilot` | `~/dev/skills/skills/ace-flowpilot` | hub ✅ |
| `~/IBM/ACET13/workspace/.bob/skills/ace-flowpilot` | `~/dev/skills/skills/ace-flowpilot` | hub ✅ (previous Toolkit copy kept at `ace-flowpilot.toolkit-backup/`) |

### User-level — `~/.agents/skills/`

| Link | Target | Status |
| --- | --- | --- |
| `~/.agents/skills/ace-message-flow` | `~/IBM/ACET13/workspace/.bob/skills/ace-flowpilot/skills/ace-message-flow` | toolkit ⚠️ repoint to hub |
| `~/.agents/skills/ace-esql` | `~/IBM/ACET13/workspace/.bob/skills/ace-flowpilot/skills/ace-esql` | toolkit ⚠️ repoint to hub |
| `~/.agents/skills/ace-project-setup` | `~/IBM/ACET13/workspace/.bob/skills/ace-flowpilot/skills/ace-project-setup` | toolkit ⚠️ repoint to hub |
| `~/.agents/skills/ace-java-compute` | `~/IBM/ACET13/workspace/.bob/skills/ace-flowpilot/skills/ace-java-compute` | toolkit ⚠️ repoint to hub |
| `~/.agents/skills/ace-connector-flows` | `~/IBM/ACET13/workspace/.bob/skills/ace-flowpilot/skills/ace-connector-flows` | toolkit ⚠️ repoint to hub |
| `~/.agents/skills/ace-subflow` | `~/IBM/ACET13/workspace/.bob/skills/ace-flowpilot/skills/ace-subflow` | toolkit ⚠️ repoint to hub |
| `~/.agents/skills/shared` | `~/IBM/ACET13/workspace/.bob/skills/ace-flowpilot/skills/shared` | toolkit ⚠️ repoint to hub |

### homelab-iac — `.github/skills/`

| Link | Target | Status |
| --- | --- | --- |
| `~/dev/homelab-iac/.github/skills/ace-ops` | `~/dev/skills/skills/ace-ops` | hub ✅ |
| `~/dev/homelab-iac/.github/skills/proxmox-terraform` | `~/dev/skills/skills/proxmox-terraform` | hub ✅ |
| `~/dev/homelab-iac/.github/skills/concise-mode` | `~/dev/skills/skills/concise-mode` | hub ✅ |

### Not yet linked (planned — see spec)

| Link | Target | Status |
| --- | --- | --- |
| `~/.agents/skills/ace-ops` | `~/dev/skills/skills/ace-ops` | pending migration |
| `~/.agents/skills/proxmox-terraform` | `~/dev/skills/skills/proxmox-terraform` | pending migration |
| `~/.agents/skills/concise-mode` | `~/dev/skills/skills/concise-mode` | pending migration |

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