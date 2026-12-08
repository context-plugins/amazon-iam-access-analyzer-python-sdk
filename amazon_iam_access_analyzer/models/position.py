from __future__ import annotations

from typing_extensions import TypedDict

from ..core import SdkBaseModel


class Position(SdkBaseModel):
    line: int
    """The line of the position, starting from 1."""

    column: int
    """The column of the position, starting from 0."""

    offset: int
    """The offset within the policy that corresponds to the position, starting from 0."""


class PositionDict(TypedDict):
    line: int
    column: int
    offset: int
