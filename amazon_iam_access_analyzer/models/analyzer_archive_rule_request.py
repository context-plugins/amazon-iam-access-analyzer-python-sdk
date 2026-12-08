from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .criterion import Criterion, CriterionDict


class AnalyzerArchiveRuleRequest(SdkBaseModel):
    rule_name: str = Field(alias="ruleName")
    """The name of the rule to create."""

    filter: dict[str, Criterion]
    """The criteria for the rule."""

    client_token: Optional[str] = Field(default=UNSET, alias="clientToken")
    """A client token."""


class AnalyzerArchiveRuleRequestDict(TypedDict):
    rule_name: str
    filter: dict[str, CriterionDict]
    client_token: NotRequired[str]
