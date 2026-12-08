from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, RFC3339DateTime, SdkBaseModel
from .access_preview_status_reason import AccessPreviewStatusReason, AccessPreviewStatusReasonDict
from .configuration import Configuration, ConfigurationDict


class AccessPreview(SdkBaseModel):
    id: str
    """The unique ID for the access preview."""

    analyzer_arn: str = Field(alias="analyzerArn")
    """The ARN of the analyzer used to generate the access preview."""

    configurations: dict[str, Configuration]
    """A map of resource ARNs for the proposed resource configuration."""

    created_at: RFC3339DateTime = Field(alias="createdAt")
    """The time at which the access preview was created."""

    status: str
    """The status of the access preview. Creating - The access preview creation is in progress. Completed - The access
    preview is complete. You can preview findings for external access to the resource. Failed - The access preview
    creation has failed."""

    status_reason: Optional[AccessPreviewStatusReason] = Field(default=UNSET, alias="statusReason")


class AccessPreviewDict(TypedDict):
    id: str
    analyzer_arn: str
    configurations: dict[str, ConfigurationDict]
    created_at: RFC3339DateTime
    status: str
    status_reason: NotRequired[AccessPreviewStatusReasonDict]
