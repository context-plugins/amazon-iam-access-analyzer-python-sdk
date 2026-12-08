from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, RFC3339DateTime, SdkBaseModel
from .finding_details import FindingDetails, FindingDetailsDict


class GetFindingV2Response(SdkBaseModel):
    analyzed_at: RFC3339DateTime = Field(alias="analyzedAt")
    """The time at which the resource-based policy or IAM entity that generated the finding was analyzed."""

    created_at: RFC3339DateTime = Field(alias="createdAt")
    """The time at which the finding was created."""

    error: Optional[str] = UNSET
    """An error."""

    id: str
    """The ID of the finding to retrieve."""

    next_token: Optional[str] = Field(default=UNSET, alias="nextToken")
    """A token used for pagination of results returned."""

    resource: Optional[str] = UNSET
    """The resource that generated the finding."""

    resource_type: str = Field(alias="resourceType")
    """The type of the resource identified in the finding."""

    resource_owner_account: str = Field(alias="resourceOwnerAccount")
    """Tye Amazon Web Services account ID that owns the resource."""

    status: str
    """The status of the finding."""

    updated_at: RFC3339DateTime = Field(alias="updatedAt")
    """The time at which the finding was updated."""

    finding_details: list[FindingDetails] = Field(alias="findingDetails")
    """A localized message that explains the finding and provides guidance on how to address it."""

    finding_type: Optional[str] = Field(default=UNSET, alias="findingType")
    """The type of the finding. For external access analyzers, the type is ExternalAccess. For unused access analyzers,
    the type can be UnusedIAMRole, UnusedIAMUserAccessKey, UnusedIAMUserPassword, or UnusedPermission. For internal
    access analyzers, the type is InternalAccess."""


class GetFindingV2ResponseDict(TypedDict):
    analyzed_at: RFC3339DateTime
    created_at: RFC3339DateTime
    error: NotRequired[str]
    id: str
    next_token: NotRequired[str]
    resource: NotRequired[str]
    resource_type: str
    resource_owner_account: str
    status: str
    updated_at: RFC3339DateTime
    finding_details: list[FindingDetailsDict]
    finding_type: NotRequired[str]
