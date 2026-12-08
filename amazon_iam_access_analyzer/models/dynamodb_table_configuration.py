from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel


class DynamodbTableConfiguration(SdkBaseModel):
    table_policy: Optional[str] = Field(default=UNSET, alias="tablePolicy")
    """The proposed resource policy defining who can access or manage the DynamoDB table."""


class DynamodbTableConfigurationDict(TypedDict):
    table_policy: NotRequired[str]
