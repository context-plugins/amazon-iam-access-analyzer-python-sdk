from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .criterion import Criterion, CriterionDict
from .sort_criteria import SortCriteria, SortCriteriaDict


class Findingv2Request(SdkBaseModel):
    analyzer_arn: str = Field(alias="analyzerArn")
    """The ARN of the analyzer to retrieve findings from."""

    filter: Optional[dict[str, Criterion]] = UNSET
    """A filter to match for the findings to return."""

    max_results: Optional[int] = Field(default=UNSET, alias="maxResults")
    """The maximum number of results to return in the response."""

    next_token: Optional[str] = Field(default=UNSET, alias="nextToken")
    """A token used for pagination of results returned."""

    sort: Optional[SortCriteria] = UNSET


class Findingv2RequestDict(TypedDict):
    analyzer_arn: str
    filter: NotRequired[dict[str, CriterionDict]]
    max_results: NotRequired[int]
    next_token: NotRequired[str]
    sort: NotRequired[SortCriteriaDict]
