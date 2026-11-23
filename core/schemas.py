"""Pydantic schemas shared by ResearchPilot AI components."""

from typing import Literal

from pydantic import BaseModel, ConfigDict, Field, field_validator


class ResearchRequest(BaseModel):
    """A user-supplied research request."""

    model_config = ConfigDict(str_strip_whitespace=True, extra="forbid")

    query: str = Field(
        min_length=10,
        max_length=5000,
        description="A specific research question or research objective.",
    )
    depth: Literal["quick", "standard", "deep"] = "standard"

    @field_validator("query")
    @classmethod
    def query_must_contain_non_whitespace(cls, value: str) -> str:
        if not value.strip():
            raise ValueError("Research query cannot be empty.")
        return value


class ResearchPlan(BaseModel):
    """A structured plan generated from a validated research request."""

    model_config = ConfigDict(str_strip_whitespace=True, extra="forbid")

    objective: str = Field(min_length=10, max_length=1000)
    research_questions: list[str] = Field(min_length=1, max_length=12)
    search_queries: list[str] = Field(min_length=1, max_length=20)
    source_types: list[str] = Field(min_length=1, max_length=10)
    deliverables: list[str] = Field(min_length=1, max_length=10)
    completion_criteria: list[str] = Field(min_length=1, max_length=12)

    @field_validator(
        "research_questions",
        "search_queries",
        "source_types",
        "deliverables",
        "completion_criteria",
    )
    @classmethod
    def list_items_must_be_nonempty(cls, items: list[str]) -> list[str]:
        cleaned = [item.strip() for item in items]
        if any(not item for item in cleaned):
            raise ValueError("List items must not be empty.")
        return cleaned
