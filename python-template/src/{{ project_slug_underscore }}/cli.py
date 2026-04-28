"""Typer CLI for the browser agent."""

import asyncio

import typer
from rich import print

from {{ project_slug_underscore }}.agent import run as run_task

app = typer.Typer(help="{{ project_description }}", add_completion=False)


@app.command("run")
def run_cmd(task: str = typer.Argument(..., help="Natural-language task for the agent.")) -> None:
    """Run a single browser task."""
    answer = asyncio.run(run_task(task))
    print(f"[green]Done.[/green]\n{answer}")
