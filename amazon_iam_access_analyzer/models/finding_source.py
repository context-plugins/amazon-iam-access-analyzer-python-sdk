from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .finding_source_detail import FindingSourceDetail, FindingSourceDetailDict


class FindingSource(SdkBaseModel):
    type_: str = Field(alias="type")
    """Indicates the type of access that generated the finding."""

    detail: Optional[FindingSourceDetail] = UNSET


class FindingSourceDict(TypedDict):
    type_: str
    detail: NotRequired[FindingSourceDetailDict]
