from __future__ import annotations

from pydantic import Field
from typing_extensions import TypedDict

from ..core import SdkBaseModel


class AnalyzedResourceSummary(SdkBaseModel):
    resource_arn: str = Field(alias="resourceArn")
    """The ARN of the analyzed resource."""

    resource_owner_account: str = Field(alias="resourceOwnerAccount")
    """The Amazon Web Services account ID that owns the resource."""

    resource_type: str = Field(alias="resourceType")
    """The type of resource that was analyzed."""


class AnalyzedResourceSummaryDict(TypedDict):
    resource_arn: str
    resource_owner_account: str
    resource_type: str
