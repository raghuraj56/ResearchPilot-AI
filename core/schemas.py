"""Pydantic schemas shared by ResearchPilot AI components."""

from typing import Literal

from pydantic import BaseModel, ConfigDict, Field, field_validator, model_validator


_DEPTH_LIMITS = {
    "quick": {"research_questions": (2, 3), "search_queries": (3, 5)},
    "standard": {"research_questions": (4, 6), "search_queries": (6, 10)},
    "deep": {"research_questions": (7, 10), "search_queries": (10, 16)},
}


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

    depth: Literal["quick", "standard", "deep"]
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

    @model_validator(mode="after")
    def validate_depth_specific_counts(self):
        """Ensure plan coverage matches the requested research depth."""
        limits = _DEPTH_LIMITS[self.depth]
        for field_name, (minimum, maximum) in limits.items():
            count = len(getattr(self, field_name))
            if not minimum <= count <= maximum:
                raise ValueError(
                    f"{self.depth} plans require {minimum}-{maximum} "
                    f"{field_name.replace('_', ' ')}; received {count}."
                )
        return self
