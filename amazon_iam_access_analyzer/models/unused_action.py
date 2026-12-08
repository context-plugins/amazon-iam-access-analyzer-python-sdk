from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, RFC3339DateTime, SdkBaseModel


class UnusedAction(SdkBaseModel):
    action: str
    """The action for which the unused access finding was generated."""

    last_accessed: Optional[RFC3339DateTime] = Field(default=UNSET, alias="lastAccessed")
    """The time at which the action was last accessed."""


class UnusedActionDict(TypedDict):
    action: str
    last_accessed: NotRequired[RFC3339DateTime]
