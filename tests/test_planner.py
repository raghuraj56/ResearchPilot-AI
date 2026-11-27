from types import SimpleNamespace

import pytest
from pydantic import ValidationError

from agents.planner import generate_research_plan
from app.config import Settings
from core.schemas import ResearchPlan, ResearchRequest


def valid_plan(depth="deep") -> ResearchPlan:
    question_counts = {"quick": 2, "standard": 4, "deep": 7}
    query_counts = {"quick": 3, "standard": 6, "deep": 10}
    return ResearchPlan(
        depth=depth,
        objective="Assess the adoption and measurable impact of generative AI.",
        research_questions=[
            f"Which sector reports adoption pattern {i}?"
            for i in range(question_counts[depth])
        ],
        search_queries=[
            f"{2025 - i} generative AI enterprise adoption survey"
            for i in range(query_counts[depth])
        ],
        source_types=["peer-reviewed studies", "official industry surveys"],
        deliverables=["Evidence matrix", "Summary of adoption patterns"],
        completion_criteria=[
            "Every key finding is linked to a traceable source."
        ],
    )


class FakeResponses:
    def __init__(self, parsed):
        self.parsed = parsed
        self.kwargs = None

    def parse(self, **kwargs):
        self.kwargs = kwargs
        return SimpleNamespace(output_parsed=self.parsed)


class FakeClient:
    def __init__(self, parsed):
        self.responses = FakeResponses(parsed)


def test_generate_research_plan_uses_structured_output():
    expected = valid_plan()
    client = FakeClient(expected)
    settings = Settings(openai_model="test-model")

    result = generate_research_plan(
        ResearchRequest(
            query="How is generative AI changing clinical research?",
            depth="deep",
        ),
        client=client,
        settings=settings,
    )

    assert result == expected
    assert client.responses.kwargs["model"] == "test-model"
    assert client.responses.kwargs["text_format"] is ResearchPlan
    assert "deep" in client.responses.kwargs["input"]


def test_generate_research_plan_validates_mapping_output():
    expected = valid_plan(depth="standard")
    client = FakeClient(expected.model_dump())

    result = generate_research_plan(
        ResearchRequest(query="What drives renewable energy adoption?"),
        client=client,
        settings=Settings(openai_model="test-model"),
    )

    assert isinstance(result, ResearchPlan)
    assert result.objective == expected.objective


def test_missing_structured_output_raises_clear_error():
    client = FakeClient(None)

    with pytest.raises(RuntimeError, match="did not return a structured"):
        generate_research_plan(
            ResearchRequest(query="What drives renewable energy adoption?"),
            client=client,
            settings=Settings(openai_model="test-model"),
        )


def test_invalid_model_mapping_is_rejected():
    client = FakeClient({"objective": "Too short"})

    with pytest.raises(ValidationError):
        generate_research_plan(
            ResearchRequest(query="What drives renewable energy adoption?"),
            client=client,
            settings=Settings(openai_model="test-model"),
        )


def test_plan_depth_must_match_request_depth():
    client = FakeClient(valid_plan(depth="quick"))

    with pytest.raises(ValueError, match="does not match requested depth"):
        generate_research_plan(
            ResearchRequest(
                query="What drives renewable energy adoption?",
                depth="standard",
            ),
            client=client,
            settings=Settings(openai_model="test-model"),
        )


def test_missing_api_key_fails_before_network_call():
    with pytest.raises(RuntimeError, match="OPENAI_API_KEY is not configured"):
        generate_research_plan(
            ResearchRequest(query="What drives renewable energy adoption?"),
            settings=Settings(openai_api_key=None),
        )
