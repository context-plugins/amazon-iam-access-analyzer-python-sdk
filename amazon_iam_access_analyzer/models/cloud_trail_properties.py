from __future__ import annotations

from pydantic import Field
from typing_extensions import TypedDict

from ..core import RFC3339DateTime, SdkBaseModel
from .trail_properties import TrailProperties, TrailPropertiesDict


class CloudTrailProperties(SdkBaseModel):
    trail_properties: list[TrailProperties] = Field(alias="trailProperties")
    """A TrailProperties object that contains settings for trail properties."""

    start_time: RFC3339DateTime = Field(alias="startTime")
    """The start of the time range for which IAM Access Analyzer reviews your CloudTrail events. Events with a timestamp
    before this time are not considered to generate a policy."""

    end_time: RFC3339DateTime = Field(alias="endTime")
    """The end of the time range for which IAM Access Analyzer reviews your CloudTrail events. Events with a timestamp
    after this time are not considered to generate a policy. If this is not included in the request, the default value
    is the current time."""


class CloudTrailPropertiesDict(TypedDict):
    trail_properties: list[TrailPropertiesDict]
    start_time: RFC3339DateTime
    end_time: RFC3339DateTime
