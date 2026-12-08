from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, RFC3339DateTime, SdkBaseModel
from .access_preview_status_reason import AccessPreviewStatusReason, AccessPreviewStatusReasonDict


class AccessPreviewSummary(SdkBaseModel):
    id: str
    """The unique ID for the access preview."""

    analyzer_arn: str = Field(alias="analyzerArn")
    """The ARN of the analyzer used to generate the access preview."""

    created_at: RFC3339DateTime = Field(alias="createdAt")
    """The time at which the access preview was created."""

    status: str
    """The status of the access preview. Creating - The access preview creation is in progress. Completed - The access
    preview is complete and previews the findings for external access to the resource. Failed - The access preview
    creation has failed."""

    status_reason: Optional[AccessPreviewStatusReason] = Field(default=UNSET, alias="statusReason")


class AccessPreviewSummaryDict(TypedDict):
    id: str
    analyzer_arn: str
    created_at: RFC3339DateTime
    status: str
    status_reason: NotRequired[AccessPreviewStatusReasonDict]
