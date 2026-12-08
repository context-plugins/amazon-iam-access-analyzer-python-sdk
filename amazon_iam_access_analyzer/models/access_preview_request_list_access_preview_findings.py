from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .criterion import Criterion, CriterionDict


class AccessPreviewRequestListAccessPreviewFindings(SdkBaseModel):
    analyzer_arn: str = Field(alias="analyzerArn")
    """The ARN of the analyzer used to generate the access."""

    filter: Optional[dict[str, Criterion]] = UNSET
    """Criteria to filter the returned findings."""

    next_token: Optional[str] = Field(default=UNSET, alias="nextToken")
    """A token used for pagination of results returned."""

    max_results: Optional[int] = Field(default=UNSET, alias="maxResults")
    """The maximum number of results to return in the response."""


class AccessPreviewRequestListAccessPreviewFindingsDict(TypedDict):
    analyzer_arn: str
    filter: NotRequired[dict[str, CriterionDict]]
    next_token: NotRequired[str]
    max_results: NotRequired[int]
