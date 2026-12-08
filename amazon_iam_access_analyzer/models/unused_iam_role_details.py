from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, RFC3339DateTime, SdkBaseModel


class UnusedIamRoleDetails(SdkBaseModel):
    last_accessed: Optional[RFC3339DateTime] = Field(default=UNSET, alias="lastAccessed")
    """The time at which the role was last accessed."""


class UnusedIamRoleDetailsDict(TypedDict):
    last_accessed: NotRequired[RFC3339DateTime]
