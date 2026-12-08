from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel


class InternalAccessResourceTypeDetails(SdkBaseModel):
    total_active_findings: Optional[int] = Field(default=UNSET, alias="totalActiveFindings")
    """The total number of active findings for the resource type in the internal access analyzer."""

    total_resolved_findings: Optional[int] = Field(default=UNSET, alias="totalResolvedFindings")
    """The total number of resolved findings for the resource type in the internal access analyzer."""

    total_archived_findings: Optional[int] = Field(default=UNSET, alias="totalArchivedFindings")
    """The total number of archived findings for the resource type in the internal access analyzer."""


class InternalAccessResourceTypeDetailsDict(TypedDict):
    total_active_findings: NotRequired[int]
    total_resolved_findings: NotRequired[int]
    total_archived_findings: NotRequired[int]
