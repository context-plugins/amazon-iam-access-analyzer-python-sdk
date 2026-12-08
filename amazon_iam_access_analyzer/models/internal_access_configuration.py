from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .internal_access_analysis_rule import InternalAccessAnalysisRule, InternalAccessAnalysisRuleDict


class InternalAccessConfiguration(SdkBaseModel):
    analysis_rule: Optional[InternalAccessAnalysisRule] = Field(default=UNSET, alias="analysisRule")


class InternalAccessConfigurationDict(TypedDict):
    analysis_rule: NotRequired[InternalAccessAnalysisRuleDict]
