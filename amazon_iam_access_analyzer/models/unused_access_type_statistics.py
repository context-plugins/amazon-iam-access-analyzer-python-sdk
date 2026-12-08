from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel


class UnusedAccessTypeStatistics(SdkBaseModel):
    unused_access_type: Optional[str] = Field(default=UNSET, alias="unusedAccessType")
    """The type of unused access."""

    total: Optional[int] = UNSET
    """The total number of findings for the specified unused access type."""


class UnusedAccessTypeStatisticsDict(TypedDict):
    unused_access_type: NotRequired[str]
    total: NotRequired[int]
