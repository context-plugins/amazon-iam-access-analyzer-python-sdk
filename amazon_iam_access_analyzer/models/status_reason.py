from __future__ import annotations

from typing_extensions import TypedDict

from ..core import SdkBaseModel


class StatusReason(SdkBaseModel):
    code: str
    """The reason code for the current status of the analyzer."""


class StatusReasonDict(TypedDict):
    code: str
