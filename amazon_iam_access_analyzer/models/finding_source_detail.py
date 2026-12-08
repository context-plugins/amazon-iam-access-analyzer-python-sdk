from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel


class FindingSourceDetail(SdkBaseModel):
    access_point_arn: Optional[str] = Field(default=UNSET, alias="accessPointArn")
    """The ARN of the access point that generated the finding. The ARN format depends on whether the ARN represents an
    access point or a multi-region access point."""

    access_point_account: Optional[str] = Field(default=UNSET, alias="accessPointAccount")
    """The account of the cross-account access point that generated the finding."""


class FindingSourceDetailDict(TypedDict):
    access_point_arn: NotRequired[str]
    access_point_account: NotRequired[str]
