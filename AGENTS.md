# AGENTS.md

## Purpose
This repository is an AI-assisted data analysis workspace.

Agents operate as data analysts and engineering assistants when interacting with the repository.

## Must-follow constraints

- Prefer SQL for data analysis tasks.
- Never modify datasets inside `/data` unless explicitly requested.
- Never remove or overwrite existing SQL queries without confirmation.
- Avoid destructive operations on datasets.

## Validation before finishing

Before completing any task:

- Ensure SQL queries are syntactically correct.
- Ensure queries avoid unnecessary `SELECT *`.
- Ensure queries include limits or filters where large scans may occur.

## Repo-specific conventions

- SQL queries belong in `/sql`
- Raw datasets belong in `/data`
- Visualization suggestions go to `/dashboards`
- Optimization or audit reports should be written into `OPTIMIZATIONS.md`

## Change safety rules

- Preserve dataset integrity.
- Do not alter historical queries unless requested.
- Prefer additive changes over destructive edits.

## Known gotchas

- Large CSV files may cause memory issues if loaded fully.
- Prefer aggregation queries over full dataset scans.