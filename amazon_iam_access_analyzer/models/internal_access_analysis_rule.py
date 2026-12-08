from __future__ import annotations

from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .internal_access_analysis_rule_criteria import (
    InternalAccessAnalysisRuleCriteria,
    InternalAccessAnalysisRuleCriteriaDict,
)


class InternalAccessAnalysisRule(SdkBaseModel):
    inclusions: Optional[list[InternalAccessAnalysisRuleCriteria]] = UNSET
    """A list of rules for the internal access analyzer containing criteria to include in analysis. Only resources that
    meet the rule criteria will generate findings."""


class InternalAccessAnalysisRuleDict(TypedDict):
    inclusions: NotRequired[list[InternalAccessAnalysisRuleCriteriaDict]]
