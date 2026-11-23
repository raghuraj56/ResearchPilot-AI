import pytest
from pydantic import ValidationError

from core.schemas import ResearchPlan, ResearchRequest


def test_research_request_strips_whitespace_and_sets_default_depth():
    request = ResearchRequest(query="  Explain retrieval augmented generation.  ")

    assert request.query == "Explain retrieval augmented generation."
    assert request.depth == "standard"


@pytest.mark.parametrize("depth", ["quick", "standard", "deep"])
def test_supported_research_depths(depth):
    request = ResearchRequest(
        query="Explain retrieval augmented generation.",
        depth=depth,
    )
    assert request.depth == depth


def test_unsupported_depth_is_rejected():
    with pytest.raises(ValidationError):
        ResearchRequest(
            query="Explain retrieval augmented generation.",
            depth="extreme",
        )


def test_short_query_is_rejected():
    with pytest.raises(ValidationError):
        ResearchRequest(query="Too short")


def test_extra_request_fields_are_rejected():
    with pytest.raises(ValidationError):
        ResearchRequest(
            query="Explain retrieval augmented generation.",
            admin_override=True,
        )


def test_plan_rejects_empty_items():
    with pytest.raises(ValidationError):
        ResearchPlan(
            objective="A sufficiently detailed research objective.",
            research_questions=[""],
            search_queries=["a valid query"],
            source_types=["official sources"],
            deliverables=["report"],
            completion_criteria=["criterion"],
        )
