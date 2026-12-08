from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, RFC3339DateTime, SdkBaseModel
from .unused_action import UnusedAction, UnusedActionDict


class UnusedPermissionDetails(SdkBaseModel):
    actions: Optional[list[UnusedAction]] = UNSET
    """A list of unused actions for which the unused access finding was generated."""

    service_namespace: str = Field(alias="serviceNamespace")
    """The namespace of the Amazon Web Services service that contains the unused actions."""

    last_accessed: Optional[RFC3339DateTime] = Field(default=UNSET, alias="lastAccessed")
    """The time at which the permission was last accessed."""


class UnusedPermissionDetailsDict(TypedDict):
    actions: NotRequired[list[UnusedActionDict]]
    service_namespace: str
    last_accessed: NotRequired[RFC3339DateTime]
