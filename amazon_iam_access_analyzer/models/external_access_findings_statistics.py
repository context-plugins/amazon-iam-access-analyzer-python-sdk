from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .resource_type_details import ResourceTypeDetails, ResourceTypeDetailsDict


class ExternalAccessFindingsStatistics(SdkBaseModel):
    resource_type_statistics: Optional[dict[str, ResourceTypeDetails]] = Field(
        default=UNSET, alias="resourceTypeStatistics"
    )
    """The total number of active cross-account and public findings for each resource type of the specified external
    access analyzer."""

    total_active_findings: Optional[int] = Field(default=UNSET, alias="totalActiveFindings")
    """The number of active findings for the specified external access analyzer."""

    total_archived_findings: Optional[int] = Field(default=UNSET, alias="totalArchivedFindings")
    """The number of archived findings for the specified external access analyzer."""

    total_resolved_findings: Optional[int] = Field(default=UNSET, alias="totalResolvedFindings")
    """The number of resolved findings for the specified external access analyzer."""


class ExternalAccessFindingsStatisticsDict(TypedDict):
    resource_type_statistics: NotRequired[dict[str, ResourceTypeDetailsDict]]
    total_active_findings: NotRequired[int]
    total_archived_findings: NotRequired[int]
    total_resolved_findings: NotRequired[int]
