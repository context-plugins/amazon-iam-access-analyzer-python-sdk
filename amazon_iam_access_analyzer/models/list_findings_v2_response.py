from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .finding_summary_v2 import FindingSummaryV2, FindingSummaryV2Dict


class ListFindingsV2Response(SdkBaseModel):
    findings: list[FindingSummaryV2]
    """A list of findings retrieved from the analyzer that match the filter criteria specified, if any."""

    next_token: Optional[str] = Field(default=UNSET, alias="nextToken")
    """A token used for pagination of results returned."""


class ListFindingsV2ResponseDict(TypedDict):
    findings: list[FindingSummaryV2Dict]
    next_token: NotRequired[str]
