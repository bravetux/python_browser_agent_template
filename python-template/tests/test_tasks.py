"""The example task module exposes a TASK string."""

from {{ project_slug_underscore }}.tasks import example_research


def test_task_is_a_string() -> None:
    assert isinstance(example_research.TASK, str)
    assert len(example_research.TASK) > 10
