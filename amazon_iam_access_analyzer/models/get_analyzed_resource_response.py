from __future__ import annotations

from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .analyzed_resource import AnalyzedResource, AnalyzedResourceDict


class GetAnalyzedResourceResponse(SdkBaseModel):
    resource: Optional[AnalyzedResource] = UNSET


class GetAnalyzedResourceResponseDict(TypedDict):
    resource: NotRequired[AnalyzedResourceDict]
