from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel


class DynamodbStreamConfiguration(SdkBaseModel):
    stream_policy: Optional[str] = Field(default=UNSET, alias="streamPolicy")
    """The proposed resource policy defining who can access or manage the DynamoDB stream."""


class DynamodbStreamConfigurationDict(TypedDict):
    stream_policy: NotRequired[str]
