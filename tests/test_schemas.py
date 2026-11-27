import pytest
from pydantic import ValidationError

from core.schemas import ResearchPlan, ResearchRequest


def valid_plan(depth="standard", question_count=4, query_count=6):
    return ResearchPlan(
        depth=depth,
        objective="A sufficiently detailed research objective.",
        research_questions=[f"Research question {i}?" for i in range(question_count)],
        search_queries=[f"Search query {i}" for i in range(query_count)],
        source_types=["official sources"],
        deliverables=["report"],
        completion_criteria=["criterion"],
    )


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
            depth="standard",
            objective="A sufficiently detailed research objective.",
            research_questions=["", "question 2", "question 3", "question 4"],
            search_queries=[f"query {i}" for i in range(6)],
            source_types=["official sources"],
            deliverables=["report"],
            completion_criteria=["criterion"],
        )


@pytest.mark.parametrize(
    ("depth", "question_count", "query_count"),
    [
        ("quick", 2, 3),
        ("standard", 4, 6),
        ("deep", 7, 10),
    ],
)
def test_plan_accepts_depth_specific_minimums(depth, question_count, query_count):
    plan = valid_plan(depth, question_count, query_count)
    assert plan.depth == depth


@pytest.mark.parametrize(
    ("depth", "question_count", "query_count"),
    [
        ("quick", 1, 3),
        ("standard", 4, 5),
        ("deep", 6, 10),
    ],
)
def test_plan_rejects_insufficient_depth_coverage(depth, question_count, query_count):
    with pytest.raises(ValidationError, match="plans require"):
        valid_plan(depth, question_count, query_count)
