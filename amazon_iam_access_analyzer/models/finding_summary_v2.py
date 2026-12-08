from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, RFC3339DateTime, SdkBaseModel


class FindingSummaryV2(SdkBaseModel):
    analyzed_at: RFC3339DateTime = Field(alias="analyzedAt")
    """The time at which the resource-based policy or IAM entity that generated the finding was analyzed."""

    created_at: RFC3339DateTime = Field(alias="createdAt")
    """The time at which the finding was created."""

    error: Optional[str] = UNSET
    """The error that resulted in an Error finding."""

    id: str
    """The ID of the finding."""

    resource: Optional[str] = UNSET
    """The resource that the external principal has access to."""

    resource_type: str = Field(alias="resourceType")
    """The type of the resource that the external principal has access to."""

    resource_owner_account: str = Field(alias="resourceOwnerAccount")
    """The Amazon Web Services account ID that owns the resource."""

    status: str
    """The status of the finding."""

    updated_at: RFC3339DateTime = Field(alias="updatedAt")
    """The time at which the finding was most recently updated."""

    finding_type: Optional[str] = Field(default=UNSET, alias="findingType")
    """The type of the access finding. For external access analyzers, the type is ExternalAccess. For unused access
    analyzers, the type can be UnusedIAMRole, UnusedIAMUserAccessKey, UnusedIAMUserPassword, or UnusedPermission. For
    internal access analyzers, the type is InternalAccess."""


class FindingSummaryV2Dict(TypedDict):
    analyzed_at: RFC3339DateTime
    created_at: RFC3339DateTime
    error: NotRequired[str]
    id: str
    resource: NotRequired[str]
    resource_type: str
    resource_owner_account: str
    status: str
    updated_at: RFC3339DateTime
    finding_type: NotRequired[str]
