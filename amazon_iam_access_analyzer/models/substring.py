from __future__ import annotations

from typing_extensions import TypedDict

from ..core import SdkBaseModel


class Substring(SdkBaseModel):
    start: int
    """The start index of the substring, starting from 0."""

    length: int
    """The length of the substring."""


class SubstringDict(TypedDict):
    start: int
    length: int
