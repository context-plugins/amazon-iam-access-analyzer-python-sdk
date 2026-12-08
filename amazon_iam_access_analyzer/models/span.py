from __future__ import annotations

from typing_extensions import TypedDict

from ..core import SdkBaseModel
from .position import Position, PositionDict


class Span(SdkBaseModel):
    start: Position
    end: Position


class SpanDict(TypedDict):
    start: PositionDict
    end: PositionDict
