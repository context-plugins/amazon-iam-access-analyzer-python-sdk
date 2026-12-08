from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel


class ResourceTypeDetails(SdkBaseModel):
    total_active_public: Optional[int] = Field(default=UNSET, alias="totalActivePublic")
    """The total number of active public findings for the resource type."""

    total_active_cross_account: Optional[int] = Field(default=UNSET, alias="totalActiveCrossAccount")
    """The total number of active cross-account findings for the resource type."""

    total_active_errors: Optional[int] = Field(default=UNSET, alias="totalActiveErrors")
    """The total number of active errors for the resource type."""


class ResourceTypeDetailsDict(TypedDict):
    total_active_public: NotRequired[int]
    total_active_cross_account: NotRequired[int]
    total_active_errors: NotRequired[int]
