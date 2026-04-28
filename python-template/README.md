# {{ project_slug }}

> {{ project_description }}

A browser-using agent built on `browser-use` + Playwright, driven by **{{ llm_provider }}**.

## Quick start

```bash
cp .env.example .env
make install
make playwright          # one-time: download Chromium
make run task="Find the current population of Tokyo and report just the number"
```

## What's inside

- `src/{{ project_slug_underscore }}/agent.py` — `build_agent(task)` returns a `browser_use.Agent`.
- `src/{{ project_slug_underscore }}/llm.py` — provider factory (Anthropic or OpenAI).
- `src/{{ project_slug_underscore }}/cli.py` — Typer CLI: `run`, plus a registry of named tasks.
- `src/{{ project_slug_underscore }}/tasks/` — reusable task definitions (`example_research.py`).

## Adding a named task

```python
# src/{{ project_slug_underscore }}/tasks/my_task.py
TASK = "Open https://example.com and summarize the homepage in two sentences."
```

Then `make run task="$(uv run python -c 'from {{ project_slug_underscore }}.tasks.my_task import TASK; print(TASK)')"`.

## Testing

```bash
make test
make lint
make typecheck
```

## Docker

```bash
docker build -f docker/Dockerfile -t {{ project_slug }} .
docker run --rm -e ANTHROPIC_API_KEY=$ANTHROPIC_API_KEY {{ project_slug }} "Find the price of the latest iPhone"
```
