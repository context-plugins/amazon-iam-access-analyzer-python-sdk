from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .criterion import Criterion, CriterionDict


class AnalyzerArchiveRuleRequestUpdateArchiveRule(SdkBaseModel):
    filter: dict[str, Criterion]
    """A filter to match for the rules to update. Only rules that match the filter are updated."""

    client_token: Optional[str] = Field(default=UNSET, alias="clientToken")
    """A client token."""


class AnalyzerArchiveRuleRequestUpdateArchiveRuleDict(TypedDict):
    filter: dict[str, CriterionDict]
    client_token: NotRequired[str]
