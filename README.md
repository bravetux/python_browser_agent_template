# Python Browser Agent Template (`python_browser_agent_template`)

A Copier template for an LLM-driven browser agent built on [`browser-use`](https://github.com/browser-use/browser-use) (which wraps Playwright with an agent loop). Give it a natural-language task and watch it click around.

## Why this template
- **Battle-tested loop** — `browser-use` handles the screenshot → DOM → LLM → action loop. Hand-rolling this wastes weeks.
- **Provider-agnostic** — flip between Anthropic and OpenAI via env var.
- **CLI in the box** — `make run task="..."` to drive any task.
- **Examples folder** — `tasks/example_research.py` shows reusable task patterns.

## Technology stack
- [`browser-use`](https://github.com/browser-use/browser-use) Python SDK + [Playwright](https://playwright.dev/python/).
- LLM SDKs: [`langchain-anthropic`](https://github.com/langchain-ai/langchain) (default) or [`langchain-openai`].
- [pydantic-settings](https://docs.pydantic.dev/), [Typer](https://typer.tiangolo.com/), [Copier](https://copier.readthedocs.io/), [uv](https://docs.astral.sh/uv/), [ruff](https://docs.astral.sh/ruff/), `pre-commit`, `pytest`.

## Usage

```bash
uvx copier copy Template/python_browser_agent_template my_browser \
  --data package_name=my_browser \
  --data project_description="My browser agent" \
  --data github_username=YOU
```

## Quick start

```bash
cd my_browser
cp .env.example .env       # add API key
make install
make playwright            # one-time: install Chromium
make run task="Search for the current population of Tokyo and report it"
```

## Generated project structure

```
your-project/
├── pyproject.toml
├── Makefile
├── .env.example
├── AGENTS.md
├── src/<package>/
│   ├── settings.py
│   ├── llm.py              # provider factory
│   ├── agent.py            # build_agent(task) -> browser_use.Agent
│   ├── cli.py              # typer: run, replay
│   └── tasks/
│       └── example_research.py
├── tests/
├── docker/
└── scripts/
```

## Environment variables

| Variable | Default | Description |
|----------|---------|-------------|
| `LLM_PROVIDER` | (chosen at scaffold) | `anthropic` or `openai` |
| `ANTHROPIC_API_KEY` | | Required when Anthropic |
| `OPENAI_API_KEY` | | Required when OpenAI |
| `MODEL_ID` | `claude-sonnet-4-6` | Anthropic model |
| `OPENAI_MODEL_ID` | `gpt-4o` | OpenAI model |
| `HEADLESS` | (chosen at scaffold) | Run browser headless? |
| `MAX_STEPS` | `25` | Agent step budget per task |
| `LOG_LEVEL` | `INFO` | |

## Update an existing project

```bash
uvx copier update --defaults
```
