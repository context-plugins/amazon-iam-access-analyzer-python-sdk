from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel


class SqsQueueConfiguration(SdkBaseModel):
    queue_policy: Optional[str] = Field(default=UNSET, alias="queuePolicy")
    """The proposed resource policy for the Amazon SQS queue."""


class SqsQueueConfigurationDict(TypedDict):
    queue_policy: NotRequired[str]
