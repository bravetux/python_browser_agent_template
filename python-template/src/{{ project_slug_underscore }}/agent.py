"""Build a browser-use Agent for a given task."""

from browser_use import Agent, Browser, BrowserConfig

from {{ project_slug_underscore }}.llm import build_llm
from {{ project_slug_underscore }}.settings import get_settings


def build_agent(task: str) -> Agent:
    s = get_settings()
    browser = Browser(config=BrowserConfig(headless=s.headless))
    return Agent(task=task, llm=build_llm(), browser=browser)


async def run(task: str) -> str:
    """Run a task and return the final answer text."""
    agent = build_agent(task)
    history = await agent.run(max_steps=get_settings().max_steps)
    return history.final_result() or ""
