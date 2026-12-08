from __future__ import annotations

from pydantic import Field
from typing_extensions import TypedDict

from ..core import SdkBaseModel


class ServiceQuotaExceededException(SdkBaseModel):
    message: str
    resource_id: str = Field(alias="resourceId")
    """The resource ID."""

    resource_type: str = Field(alias="resourceType")
    """The resource type."""


class ServiceQuotaExceededExceptionDict(TypedDict):
    message: str
    resource_id: str
    resource_type: str
