from __future__ import annotations

from typing_extensions import TypedDict

from ..core import SdkBaseModel


class ValidationExceptionField(SdkBaseModel):
    name: str
    """The name of the validation exception."""

    message: str
    """A message about the validation exception."""


class ValidationExceptionFieldDict(TypedDict):
    name: str
    message: str
