from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel


class SnsTopicConfiguration(SdkBaseModel):
    topic_policy: Optional[str] = Field(default=UNSET, alias="topicPolicy")
    """The JSON policy text that defines who can access an Amazon SNS topic. For more information, see Example cases for
    Amazon SNS access control in the Amazon SNS Developer Guide."""


class SnsTopicConfigurationDict(TypedDict):
    topic_policy: NotRequired[str]
