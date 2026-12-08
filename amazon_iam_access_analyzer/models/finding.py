from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, RFC3339DateTime, SdkBaseModel
from .finding_source import FindingSource, FindingSourceDict


class Finding(SdkBaseModel):
    id: str
    """The ID of the finding."""

    principal: Optional[dict[str, str]] = UNSET
    """The external principal that has access to a resource within the zone of trust."""

    action: Optional[list[str]] = UNSET
    """The action in the analyzed policy statement that an external principal has permission to use."""

    resource: Optional[str] = UNSET
    """The resource that an external principal has access to."""

    is_public: Optional[bool] = Field(default=UNSET, alias="isPublic")
    """Indicates whether the policy that generated the finding allows public access to the resource."""

    resource_type: str = Field(alias="resourceType")
    """The type of the resource identified in the finding."""

    condition: dict[str, str]
    """The condition in the analyzed policy statement that resulted in a finding."""

    created_at: RFC3339DateTime = Field(alias="createdAt")
    """The time at which the finding was generated."""

    analyzed_at: RFC3339DateTime = Field(alias="analyzedAt")
    """The time at which the resource was analyzed."""

    updated_at: RFC3339DateTime = Field(alias="updatedAt")
    """The time at which the finding was updated."""

    status: str
    """The current status of the finding."""

    resource_owner_account: str = Field(alias="resourceOwnerAccount")
    """The Amazon Web Services account ID that owns the resource."""

    error: Optional[str] = UNSET
    """An error."""

    sources: Optional[list[FindingSource]] = UNSET
    """The sources of the finding. This indicates how the access that generated the finding is granted. It is populated
    for Amazon S3 bucket findings."""

    resource_control_policy_restriction: Optional[str] = Field(default=UNSET, alias="resourceControlPolicyRestriction")
    """The type of restriction applied to the finding by the resource owner with an Organizations resource control
    policy (RCP)."""


class FindingDict(TypedDict):
    id: str
    principal: NotRequired[dict[str, str]]
    action: NotRequired[list[str]]
    resource: NotRequired[str]
    is_public: NotRequired[bool]
    resource_type: str
    condition: dict[str, str]
    created_at: RFC3339DateTime
    analyzed_at: RFC3339DateTime
    updated_at: RFC3339DateTime
    status: str
    resource_owner_account: str
    error: NotRequired[str]
    sources: NotRequired[list[FindingSourceDict]]
    resource_control_policy_restriction: NotRequired[str]
