from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel


class AnalyzedResourceRequest(SdkBaseModel):
    analyzer_arn: str = Field(alias="analyzerArn")
    """The ARN of the analyzer to retrieve a list of analyzed resources from."""

    resource_type: Optional[str] = Field(default=UNSET, alias="resourceType")
    """The type of resource."""

    next_token: Optional[str] = Field(default=UNSET, alias="nextToken")
    """A token used for pagination of results returned."""

    max_results: Optional[int] = Field(default=UNSET, alias="maxResults")
    """The maximum number of results to return in the response."""


class AnalyzedResourceRequestDict(TypedDict):
    analyzer_arn: str
    resource_type: NotRequired[str]
    next_token: NotRequired[str]
    max_results: NotRequired[int]
