from __future__ import annotations

from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .analysis_rule_criteria import AnalysisRuleCriteria, AnalysisRuleCriteriaDict


class AnalysisRule(SdkBaseModel):
    exclusions: Optional[list[AnalysisRuleCriteria]] = UNSET
    """A list of rules for the analyzer containing criteria to exclude from analysis. Entities that meet the rule
    criteria will not generate findings."""


class AnalysisRuleDict(TypedDict):
    exclusions: NotRequired[list[AnalysisRuleCriteriaDict]]
