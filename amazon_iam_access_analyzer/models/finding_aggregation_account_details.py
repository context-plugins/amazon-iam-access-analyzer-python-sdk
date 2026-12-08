from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel


class FindingAggregationAccountDetails(SdkBaseModel):
    account: Optional[str] = UNSET
    """The ID of the Amazon Web Services account for which unused access finding details are provided."""

    number_of_active_findings: Optional[int] = Field(default=UNSET, alias="numberOfActiveFindings")
    """The number of active unused access findings for the specified Amazon Web Services account."""

    details: Optional[dict[str, int]] = UNSET
    """Provides the number of active findings for each type of unused access for the specified Amazon Web Services
    account."""


class FindingAggregationAccountDetailsDict(TypedDict):
    account: NotRequired[str]
    number_of_active_findings: NotRequired[int]
    details: NotRequired[dict[str, int]]
