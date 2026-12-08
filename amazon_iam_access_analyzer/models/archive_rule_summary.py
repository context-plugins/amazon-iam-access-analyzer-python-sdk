from __future__ import annotations

from pydantic import Field
from typing_extensions import TypedDict

from ..core import RFC3339DateTime, SdkBaseModel
from .criterion import Criterion, CriterionDict


class ArchiveRuleSummary(SdkBaseModel):
    rule_name: str = Field(alias="ruleName")
    """The name of the archive rule."""

    filter: dict[str, Criterion]
    """A filter used to define the archive rule."""

    created_at: RFC3339DateTime = Field(alias="createdAt")
    """The time at which the archive rule was created."""

    updated_at: RFC3339DateTime = Field(alias="updatedAt")
    """The time at which the archive rule was last updated."""


class ArchiveRuleSummaryDict(TypedDict):
    rule_name: str
    filter: dict[str, CriterionDict]
    created_at: RFC3339DateTime
    updated_at: RFC3339DateTime
