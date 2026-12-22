# Skills Hub

Single source of truth for agent skills (`~/dev/skills`). Do not edit copied skill files inside consuming repositories; edit the canonical files here and run `./scripts/sync.py`.

## Collections

| Area | Entry Point | Scope | Consumers |
| :--- | :--- | :--- | :--- |
| **ACE Flowpilot** | [`skills/ace-flowpilot/SKILL.md`](skills/ace-flowpilot/SKILL.md) | IBM App Connect Enterprise Toolkit flows, sub-skills, and shared guidance | `ACET13/workspace` (`.github`, `.bob`), `~/.agents/skills/` |
| **ACE Ops** | [`skills/ace-ops/SKILL.md`](skills/ace-ops/SKILL.md) | Deskmini ACE runtime operations and administration | `homelab-iac`, `~/.agents/skills/` |
| **Proxmox Terraform** | [`skills/proxmox-terraform/SKILL.md`](skills/proxmox-terraform/SKILL.md) | Proxmox infrastructure-as-code provisioning and modules | `homelab-iac`, `~/.agents/skills/` |
| **Concise Mode** | [`skills/concise-mode/SKILL.md`](skills/concise-mode/SKILL.md) | Output brevity and formatting rules for AI assistants | `homelab-iac`, `~/.agents/skills/` |

## Syncing Changes

* **Automatic:** Local `post-commit` and `post-merge` hooks in `.git/hooks/` run `./scripts/sync.py` automatically.
* **Manual:** Run `./scripts/sync.py` from the repository root after editing `manifest.json` or adding a new consumer.
