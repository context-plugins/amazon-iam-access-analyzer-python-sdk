from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .cloud_trail_properties import CloudTrailProperties, CloudTrailPropertiesDict


class GeneratedPolicyProperties(SdkBaseModel):
    is_complete: Optional[bool] = Field(default=UNSET, alias="isComplete")
    """This value is set to true if the generated policy contains all possible actions for a service that IAM Access
    Analyzer identified from the CloudTrail trail that you specified, and false otherwise."""

    principal_arn: str = Field(alias="principalArn")
    """The ARN of the IAM entity (user or role) for which you are generating a policy."""

    cloud_trail_properties: Optional[CloudTrailProperties] = Field(default=UNSET, alias="cloudTrailProperties")


class GeneratedPolicyPropertiesDict(TypedDict):
    is_complete: NotRequired[bool]
    principal_arn: str
    cloud_trail_properties: NotRequired[CloudTrailPropertiesDict]
