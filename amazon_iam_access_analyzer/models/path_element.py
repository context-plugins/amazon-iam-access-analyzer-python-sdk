from __future__ import annotations

from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .substring import Substring, SubstringDict


class PathElement(SdkBaseModel):
    """Exactly one member is set."""

    index: Optional[int] = UNSET
    """Refers to an index in a JSON array."""

    key: Optional[str] = UNSET
    """Refers to a key in a JSON object."""

    substring: Optional[Substring] = UNSET
    value: Optional[str] = UNSET
    """Refers to the value associated with a given key in a JSON object."""


class PathElementDict(TypedDict):
    index: NotRequired[int]
    key: NotRequired[str]
    substring: NotRequired[SubstringDict]
    value: NotRequired[str]
