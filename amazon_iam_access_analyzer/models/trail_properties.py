from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel


class TrailProperties(SdkBaseModel):
    cloud_trail_arn: str = Field(alias="cloudTrailArn")
    """Specifies the ARN of the trail. The format of a trail ARN is
    arn:aws:cloudtrail:us-east-2:123456789012:trail/MyTrail."""

    regions: Optional[list[str]] = UNSET
    """A list of regions to get CloudTrail data from and analyze to generate a policy."""

    all_regions: Optional[bool] = Field(default=UNSET, alias="allRegions")
    """Possible values are true or false. If set to true, IAM Access Analyzer retrieves CloudTrail data from all regions
    to analyze and generate a policy."""


class TrailPropertiesDict(TypedDict):
    cloud_trail_arn: str
    regions: NotRequired[list[str]]
    all_regions: NotRequired[bool]
