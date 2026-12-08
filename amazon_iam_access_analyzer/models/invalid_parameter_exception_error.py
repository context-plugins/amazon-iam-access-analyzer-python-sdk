from __future__ import annotations

from typing_extensions import TypedDict

from ..core import SdkBaseModel


class InvalidParameterExceptionError(SdkBaseModel):
    message: str


class InvalidParameterExceptionErrorDict(TypedDict):
    message: str
