from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .criterion import Criterion, CriterionDict
from .sort_criteria import SortCriteria, SortCriteriaDict


class FindingRequest(SdkBaseModel):
    analyzer_arn: str = Field(alias="analyzerArn")
    """The ARN of the analyzer to retrieve findings from."""

    filter: Optional[dict[str, Criterion]] = UNSET
    """A filter to match for the findings to return."""

    sort: Optional[SortCriteria] = UNSET
    next_token: Optional[str] = Field(default=UNSET, alias="nextToken")
    """A token used for pagination of results returned."""

    max_results: Optional[int] = Field(default=UNSET, alias="maxResults")
    """The maximum number of results to return in the response."""


class FindingRequestDict(TypedDict):
    analyzer_arn: str
    filter: NotRequired[dict[str, CriterionDict]]
    sort: NotRequired[SortCriteriaDict]
    next_token: NotRequired[str]
    max_results: NotRequired[int]
