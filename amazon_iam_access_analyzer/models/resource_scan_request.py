from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel


class ResourceScanRequest(SdkBaseModel):
    analyzer_arn: str = Field(alias="analyzerArn")
    """The ARN of the analyzer to use to scan the policies applied to the specified resource."""

    resource_arn: str = Field(alias="resourceArn")
    """The ARN of the resource to scan."""

    resource_owner_account: Optional[str] = Field(default=UNSET, alias="resourceOwnerAccount")
    """The Amazon Web Services account ID that owns the resource. For most Amazon Web Services resources, the owning
    account is the account in which the resource was created."""


class ResourceScanRequestDict(TypedDict):
    analyzer_arn: str
    resource_arn: str
    resource_owner_account: NotRequired[str]
