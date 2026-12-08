from __future__ import annotations

from typing_extensions import TypedDict

from ..core import SdkBaseModel


class AccessPreviewStatusReason(SdkBaseModel):
    code: str
    """The reason code for the current status of the access preview."""


class AccessPreviewStatusReasonDict(TypedDict):
    code: str
