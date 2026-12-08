from __future__ import annotations

from pydantic import Field
from typing_extensions import TypedDict

from ..core import SdkBaseModel


class ConflictException(SdkBaseModel):
    message: str
    resource_id: str = Field(alias="resourceId")
    """The ID of the resource."""

    resource_type: str = Field(alias="resourceType")
    """The resource type."""


class ConflictExceptionDict(TypedDict):
    message: str
    resource_id: str
    resource_type: str
