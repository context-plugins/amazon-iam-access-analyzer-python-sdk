from __future__ import annotations

from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .finding import Finding, FindingDict


class GetFindingResponse(SdkBaseModel):
    finding: Optional[Finding] = UNSET


class GetFindingResponseDict(TypedDict):
    finding: NotRequired[FindingDict]
