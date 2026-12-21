# ACE Flowpilot Skills

Entry point for the IBM App Connect Enterprise (ACE) skill collection in this
hub. The canonical content lives under [`skills/ace-flowpilot/`](ace-flowpilot)
and is summarised below (mirroring [`skills/ace-flowpilot/SKILL.md`](ace-flowpilot/SKILL.md)).

## Active skills
- [`skills/ace-flowpilot/skills/ace-message-flow/SKILL.md`](ace-flowpilot/skills/ace-message-flow/SKILL.md) — generic ACE Toolkit `.msgflow` creation
- [`skills/ace-flowpilot/skills/ace-connector-flows/SKILL.md`](ace-flowpilot/skills/ace-connector-flows/SKILL.md) — connector-based ACE message flows
- [`skills/ace-flowpilot/skills/ace-project-setup/SKILL.md`](ace-flowpilot/skills/ace-project-setup/SKILL.md) — Application and Policy project scaffolding
- [`skills/ace-flowpilot/skills/ace-esql/SKILL.md`](ace-flowpilot/skills/ace-esql/SKILL.md) — ACE ESQL generation and refinement
- [`skills/ace-flowpilot/skills/ace-java-compute/SKILL.md`](ace-flowpilot/skills/ace-java-compute/SKILL.md) — JavaCompute implementation
- [`skills/ace-flowpilot/skills/ace-subflow/SKILL.md`](ace-flowpilot/skills/ace-subflow/SKILL.md) — ACE Toolkit `.subflow` files

## Comparing message flows
To compare two or more `.msgflow` files, use the ace-message-flow skill and read
[`skills/ace-flowpilot/skills/shared/message-flow-comparison.md`](ace-flowpilot/skills/shared/message-flow-comparison.md)
before analysing the files.

## Shared guidance
- [`skills/ace-flowpilot/skills/shared/`](ace-flowpilot/skills/shared) — project, policy, version, review, node type, ESQL, and test guidance
- [`skills/ace-flowpilot/skills/shared/connectors/`](ace-flowpilot/skills/shared/connectors) — connector-specific guidance files

## Key cross-cutting rules
- Prefer the `ibmint` commands over legacy `mqsi*` commands for all ACE
  command-line actions — see
  [`skills/ace-flowpilot/skills/shared/ace-versions.md`](ace-flowpilot/skills/shared/ace-versions.md).
- Do not expand the collection entry point back into a monolithic skill; keep
  shared guidance under `skills/shared/` and task-specific entry points in
  separate skill folders.