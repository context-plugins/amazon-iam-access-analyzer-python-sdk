from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, RFC3339DateTime, SdkBaseModel


class UnusedIamUserAccessKeyDetails(SdkBaseModel):
    access_key_id: str = Field(alias="accessKeyId")
    """The ID of the access key for which the unused access finding was generated."""

    last_accessed: Optional[RFC3339DateTime] = Field(default=UNSET, alias="lastAccessed")
    """The time at which the access key was last accessed."""


class UnusedIamUserAccessKeyDetailsDict(TypedDict):
    access_key_id: str
    last_accessed: NotRequired[RFC3339DateTime]
