from __future__ import annotations

from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel


class Criterion(SdkBaseModel):
    eq: Optional[list[str]] = UNSET
    """An "equals" operator to match for the filter used to create the rule."""

    neq: Optional[list[str]] = UNSET
    """A "not equals" operator to match for the filter used to create the rule."""

    contains: Optional[list[str]] = UNSET
    """A "contains" operator to match for the filter used to create the rule."""

    exists: Optional[bool] = UNSET
    """An "exists" operator to match for the filter used to create the rule."""


class CriterionDict(TypedDict):
    eq: NotRequired[list[str]]
    neq: NotRequired[list[str]]
    contains: NotRequired[list[str]]
    exists: NotRequired[bool]
