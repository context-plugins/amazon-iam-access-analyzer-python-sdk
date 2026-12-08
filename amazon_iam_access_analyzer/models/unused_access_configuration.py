from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .analysis_rule import AnalysisRule, AnalysisRuleDict


class UnusedAccessConfiguration(SdkBaseModel):
    unused_access_age: Optional[int] = Field(default=UNSET, alias="unusedAccessAge")
    """The specified access age in days for which to generate findings for unused access. For example, if you specify 90
    days, the analyzer will generate findings for IAM entities within the accounts of the selected organization for any
    access that hasn't been used in 90 or more days since the analyzer's last scan. You can choose a value between 1 and
    365 days."""

    analysis_rule: Optional[AnalysisRule] = Field(default=UNSET, alias="analysisRule")


class UnusedAccessConfigurationDict(TypedDict):
    unused_access_age: NotRequired[int]
    analysis_rule: NotRequired[AnalysisRuleDict]
