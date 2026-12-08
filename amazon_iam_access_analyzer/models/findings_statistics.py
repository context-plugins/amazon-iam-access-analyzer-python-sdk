from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .external_access_findings_statistics import ExternalAccessFindingsStatistics, ExternalAccessFindingsStatisticsDict
from .internal_access_findings_statistics import InternalAccessFindingsStatistics, InternalAccessFindingsStatisticsDict
from .unused_access_findings_statistics import UnusedAccessFindingsStatistics, UnusedAccessFindingsStatisticsDict


class FindingsStatistics(SdkBaseModel):
    """Exactly one member is set."""

    external_access_findings_statistics: Optional[ExternalAccessFindingsStatistics] = Field(
        default=UNSET, alias="externalAccessFindingsStatistics"
    )
    internal_access_findings_statistics: Optional[InternalAccessFindingsStatistics] = Field(
        default=UNSET, alias="internalAccessFindingsStatistics"
    )
    unused_access_findings_statistics: Optional[UnusedAccessFindingsStatistics] = Field(
        default=UNSET, alias="unusedAccessFindingsStatistics"
    )


class FindingsStatisticsDict(TypedDict):
    external_access_findings_statistics: NotRequired[ExternalAccessFindingsStatisticsDict]
    internal_access_findings_statistics: NotRequired[InternalAccessFindingsStatisticsDict]
    unused_access_findings_statistics: NotRequired[UnusedAccessFindingsStatisticsDict]
