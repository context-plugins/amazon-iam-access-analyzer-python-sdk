from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .analyzed_resource_summary import AnalyzedResourceSummary, AnalyzedResourceSummaryDict


class ListAnalyzedResourcesResponse(SdkBaseModel):
    analyzed_resources: list[AnalyzedResourceSummary] = Field(alias="analyzedResources")
    """A list of resources that were analyzed."""

    next_token: Optional[str] = Field(default=UNSET, alias="nextToken")
    """A token used for pagination of results returned."""


class ListAnalyzedResourcesResponseDict(TypedDict):
    analyzed_resources: list[AnalyzedResourceSummaryDict]
    next_token: NotRequired[str]
