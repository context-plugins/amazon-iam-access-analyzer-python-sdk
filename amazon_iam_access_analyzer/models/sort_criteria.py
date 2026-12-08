from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel


class SortCriteria(SdkBaseModel):
    attribute_name: Optional[str] = Field(default=UNSET, alias="attributeName")
    """The name of the attribute to sort on."""

    order_by: Optional[str] = Field(default=UNSET, alias="orderBy")
    """The sort order, ascending or descending."""


class SortCriteriaDict(TypedDict):
    attribute_name: NotRequired[str]
    order_by: NotRequired[str]
