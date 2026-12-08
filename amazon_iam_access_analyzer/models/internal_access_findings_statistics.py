from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .internal_access_resource_type_details import (
    InternalAccessResourceTypeDetails,
    InternalAccessResourceTypeDetailsDict,
)


class InternalAccessFindingsStatistics(SdkBaseModel):
    resource_type_statistics: Optional[dict[str, InternalAccessResourceTypeDetails]] = Field(
        default=UNSET, alias="resourceTypeStatistics"
    )
    """The total number of active findings for each resource type of the specified internal access analyzer."""

    total_active_findings: Optional[int] = Field(default=UNSET, alias="totalActiveFindings")
    """The number of active findings for the specified internal access analyzer."""

    total_archived_findings: Optional[int] = Field(default=UNSET, alias="totalArchivedFindings")
    """The number of archived findings for the specified internal access analyzer."""

    total_resolved_findings: Optional[int] = Field(default=UNSET, alias="totalResolvedFindings")
    """The number of resolved findings for the specified internal access analyzer."""


class InternalAccessFindingsStatisticsDict(TypedDict):
    resource_type_statistics: NotRequired[dict[str, InternalAccessResourceTypeDetailsDict]]
    total_active_findings: NotRequired[int]
    total_archived_findings: NotRequired[int]
    total_resolved_findings: NotRequired[int]
