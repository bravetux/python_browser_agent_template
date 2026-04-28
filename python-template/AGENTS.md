# Coding-agent guidelines for {{ project_slug }}

This is a **browser-using agent**. When editing this codebase:

## Layout
- `src/{{ project_slug_underscore }}/agent.py` — `build_agent(task)` returns a `browser_use.Agent`. Centralize all agent-construction logic here.
- `src/{{ project_slug_underscore }}/llm.py` — provider factory. Add a new provider by adding a branch here, not in `agent.py`.
- `src/{{ project_slug_underscore }}/cli.py` — Typer CLI.
- `src/{{ project_slug_underscore }}/tasks/` — reusable task strings. One file per task; expose a top-level `TASK` constant.

## Conventions
- Tasks should be **declarative natural language** — describe the goal, not the steps.
- For complex flows, break into multiple sequential `agent.run(task=...)` calls rather than one giant prompt.
- Never hardcode credentials. Read all config from `Settings` (loaded from `.env`).

## Quality gates
- `make lint` — Ruff
- `make typecheck` — ty
- `make test` — pytest
- pre-commit hooks run on every commit (installed by `make install`).
