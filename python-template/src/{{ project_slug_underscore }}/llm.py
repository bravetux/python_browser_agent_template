"""LLM provider factory for the browser agent."""

from {{ project_slug_underscore }}.settings import get_settings


def build_llm():
    """Return a LangChain-compatible chat model the browser-use Agent can drive."""
    s = get_settings()
{% if llm_provider == "anthropic" %}
    from langchain_anthropic import ChatAnthropic

    if not s.anthropic_api_key:
        raise RuntimeError("ANTHROPIC_API_KEY is required for llm_provider=anthropic")
    return ChatAnthropic(model=s.model_id, api_key=s.anthropic_api_key, temperature=0.0)
{% elif llm_provider == "openai" %}
    from langchain_openai import ChatOpenAI

    if not s.openai_api_key:
        raise RuntimeError("OPENAI_API_KEY is required for llm_provider=openai")
    return ChatOpenAI(model=s.openai_model_id, api_key=s.openai_api_key, temperature=0.0)
{% endif %}
