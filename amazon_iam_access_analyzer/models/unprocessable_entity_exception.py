from __future__ import annotations

from typing_extensions import TypedDict

from ..core import SdkBaseModel


class UnprocessableEntityException(SdkBaseModel):
    message: str


class UnprocessableEntityExceptionDict(TypedDict):
    message: str
