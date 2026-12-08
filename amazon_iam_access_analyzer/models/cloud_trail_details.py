from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, RFC3339DateTime, SdkBaseModel
from .trail import Trail, TrailDict


class CloudTrailDetails(SdkBaseModel):
    trails: list[Trail]
    """A Trail object that contains settings for a trail."""

    access_role: str = Field(alias="accessRole")
    """The ARN of the service role that IAM Access Analyzer uses to access your CloudTrail trail and service last
    accessed information."""

    start_time: RFC3339DateTime = Field(alias="startTime")
    """The start of the time range for which IAM Access Analyzer reviews your CloudTrail events. Events with a timestamp
    before this time are not considered to generate a policy."""

    end_time: Optional[RFC3339DateTime] = Field(default=UNSET, alias="endTime")
    """The end of the time range for which IAM Access Analyzer reviews your CloudTrail events. Events with a timestamp
    after this time are not considered to generate a policy. If this is not included in the request, the default value
    is the current time."""


class CloudTrailDetailsDict(TypedDict):
    trails: list[TrailDict]
    access_role: str
    start_time: RFC3339DateTime
    end_time: NotRequired[RFC3339DateTime]
