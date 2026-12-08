from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel


class ReasonSummary(SdkBaseModel):
    description: Optional[str] = UNSET
    """A description of the reasoning of a result of checking for access."""

    statement_index: Optional[int] = Field(default=UNSET, alias="statementIndex")
    """The index number of the reason statement."""

    statement_id: Optional[str] = Field(default=UNSET, alias="statementId")
    """The identifier for the reason statement."""


class ReasonSummaryDict(TypedDict):
    description: NotRequired[str]
    statement_index: NotRequired[int]
    statement_id: NotRequired[str]
