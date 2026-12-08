from __future__ import annotations

from typing_extensions import TypedDict

from ..core import SdkBaseModel


class CreateAccessPreviewResponse(SdkBaseModel):
    id: str
    """The unique ID for the access preview."""


class CreateAccessPreviewResponseDict(TypedDict):
    id: str
