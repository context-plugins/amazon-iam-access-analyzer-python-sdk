from __future__ import annotations

from pydantic import Field
from typing_extensions import TypedDict

from ..core import SdkBaseModel
from .criterion import Criterion, CriterionDict


class InlineArchiveRule(SdkBaseModel):
    rule_name: str = Field(alias="ruleName")
    """The name of the rule."""

    filter: dict[str, Criterion]
    """The condition and values for a criterion."""


class InlineArchiveRuleDict(TypedDict):
    rule_name: str
    filter: dict[str, CriterionDict]
