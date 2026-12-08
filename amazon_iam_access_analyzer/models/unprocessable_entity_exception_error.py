from __future__ import annotations

from typing_extensions import TypedDict

from ..core import SdkBaseModel


class UnprocessableEntityExceptionError(SdkBaseModel):
    message: str


class UnprocessableEntityExceptionErrorDict(TypedDict):
    message: str
