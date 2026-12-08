from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .analyzer_summary import AnalyzerSummary, AnalyzerSummaryDict


class ListAnalyzersResponse(SdkBaseModel):
    analyzers: list[AnalyzerSummary]
    """The analyzers retrieved."""

    next_token: Optional[str] = Field(default=UNSET, alias="nextToken")
    """A token used for pagination of results returned."""


class ListAnalyzersResponseDict(TypedDict):
    analyzers: list[AnalyzerSummaryDict]
    next_token: NotRequired[str]
