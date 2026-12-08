from __future__ import annotations

from typing_extensions import TypedDict

from ..core import SdkBaseModel
from .analyzer_summary import AnalyzerSummary, AnalyzerSummaryDict


class GetAnalyzerResponse(SdkBaseModel):
    analyzer: AnalyzerSummary


class GetAnalyzerResponseDict(TypedDict):
    analyzer: AnalyzerSummaryDict
