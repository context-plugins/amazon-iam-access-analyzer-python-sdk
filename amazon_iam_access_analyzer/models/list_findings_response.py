from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .finding_summary import FindingSummary, FindingSummaryDict


class ListFindingsResponse(SdkBaseModel):
    findings: list[FindingSummary]
    """A list of findings retrieved from the analyzer that match the filter criteria specified, if any."""

    next_token: Optional[str] = Field(default=UNSET, alias="nextToken")
    """A token used for pagination of results returned."""


class ListFindingsResponseDict(TypedDict):
    findings: list[FindingSummaryDict]
    next_token: NotRequired[str]
