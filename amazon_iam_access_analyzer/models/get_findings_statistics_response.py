from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, RFC3339DateTime, SdkBaseModel
from .findings_statistics import FindingsStatistics, FindingsStatisticsDict


class GetFindingsStatisticsResponse(SdkBaseModel):
    findings_statistics: Optional[list[FindingsStatistics]] = Field(default=UNSET, alias="findingsStatistics")
    """A group of external access or unused access findings statistics."""

    last_updated_at: Optional[RFC3339DateTime] = Field(default=UNSET, alias="lastUpdatedAt")
    """The time at which the retrieval of the findings statistics was last updated. If the findings statistics have not
    been previously retrieved for the specified analyzer, this field will not be populated."""


class GetFindingsStatisticsResponseDict(TypedDict):
    findings_statistics: NotRequired[list[FindingsStatisticsDict]]
    last_updated_at: NotRequired[RFC3339DateTime]
