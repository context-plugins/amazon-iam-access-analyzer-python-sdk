from __future__ import annotations

from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .reason_summary import ReasonSummary, ReasonSummaryDict


class CheckNoNewAccessResponse(SdkBaseModel):
    result: Optional[str] = UNSET
    """The result of the check for new access. If the result is PASS, no new access is allowed by the updated policy. If
    the result is FAIL, the updated policy might allow new access."""

    message: Optional[str] = UNSET
    """The message indicating whether the updated policy allows new access."""

    reasons: Optional[list[ReasonSummary]] = UNSET
    """A description of the reasoning of the result."""


class CheckNoNewAccessResponseDict(TypedDict):
    result: NotRequired[str]
    message: NotRequired[str]
    reasons: NotRequired[list[ReasonSummaryDict]]
