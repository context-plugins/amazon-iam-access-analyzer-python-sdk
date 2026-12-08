from __future__ import annotations

from typing_extensions import TypedDict

from ..core import SdkBaseModel
from .path_element import PathElement, PathElementDict
from .span import Span, SpanDict


class Location(SdkBaseModel):
    path: list[PathElement]
    """A path in a policy, represented as a sequence of path elements."""

    span: Span


class LocationDict(TypedDict):
    path: list[PathElementDict]
    span: SpanDict
