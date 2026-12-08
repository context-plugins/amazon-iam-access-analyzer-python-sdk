from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, RFC3339DateTime, SdkBaseModel


class AnalyzedResource(SdkBaseModel):
    resource_arn: str = Field(alias="resourceArn")
    """The ARN of the resource that was analyzed."""

    resource_type: str = Field(alias="resourceType")
    """The type of the resource that was analyzed."""

    created_at: RFC3339DateTime = Field(alias="createdAt")
    """The time at which the finding was created."""

    analyzed_at: RFC3339DateTime = Field(alias="analyzedAt")
    """The time at which the resource was analyzed."""

    updated_at: RFC3339DateTime = Field(alias="updatedAt")
    """The time at which the finding was updated."""

    is_public: bool = Field(alias="isPublic")
    """Indicates whether the policy that generated the finding grants public access to the resource."""

    actions: Optional[list[str]] = UNSET
    """The actions that an external principal is granted permission to use by the policy that generated the finding."""

    shared_via: Optional[list[str]] = Field(default=UNSET, alias="sharedVia")
    """Indicates how the access that generated the finding is granted. This is populated for Amazon S3 bucket
    findings."""

    status: Optional[str] = UNSET
    """The current status of the finding generated from the analyzed resource."""

    resource_owner_account: str = Field(alias="resourceOwnerAccount")
    """The Amazon Web Services account ID that owns the resource."""

    error: Optional[str] = UNSET
    """An error message."""


class AnalyzedResourceDict(TypedDict):
    resource_arn: str
    resource_type: str
    created_at: RFC3339DateTime
    analyzed_at: RFC3339DateTime
    updated_at: RFC3339DateTime
    is_public: bool
    actions: NotRequired[list[str]]
    shared_via: NotRequired[list[str]]
    status: NotRequired[str]
    resource_owner_account: str
    error: NotRequired[str]
