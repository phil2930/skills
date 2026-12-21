# Skills Hub

Single repository containing all agent skills, organised by product/technology area.

## How to use this file

This file is the router. Find the area relevant to your task below and read the
linked `*-skills.md` entry file for that area. Each entry file lists the
available skills and their required reading order.

## Skills by area

| Area | Entry file | Description |
| --- | --- | --- |
| IBM App Connect Enterprise (ACE) | [`skills/ace-flowpilot-skills.md`](skills/ace-flowpilot-skills.md) | ACE Toolkit message flows, subflows, ESQL, JavaCompute, connector flows, project scaffolding, testing |

## Repository layout

```
skills.md                  <- this router (start here)
skills/
  <area>-skills.md         <- per-area entry file (e.g. ace-flowpilot-skills.md)
  <area>/                  <- the skill collection itself
    SKILL.md               <- collection entry point
    skills/                <- individual skills and shared guidance
```

## Conventions

- One directory per skill collection under `skills/`.
- Each collection has a `<collection>-skills.md` entry file at the `skills/`
  level that mirrors/points to the collection's own `SKILL.md`.
- Shared cross-skill guidance lives inside each collection's `skills/shared/`
  directory (or equivalent) and is referenced by relative path from the
  individual skill files, so collections remain self-contained and portable.
- Do not duplicate skill content across collections; link instead.

## Referencing this repo from other projects

See [`docs/referencing.md`](docs/referencing.md) for symlink and submodule
options.