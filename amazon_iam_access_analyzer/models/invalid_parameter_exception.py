from __future__ import annotations

from typing_extensions import TypedDict

from ..core import SdkBaseModel


class InvalidParameterException(SdkBaseModel):
    message: str


class InvalidParameterExceptionDict(TypedDict):
    message: str
