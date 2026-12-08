from __future__ import annotations

from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .reason_summary import ReasonSummary, ReasonSummaryDict


class CheckAccessNotGrantedResponse(SdkBaseModel):
    result: Optional[str] = UNSET
    """The result of the check for whether the access is allowed. If the result is PASS, the specified policy doesn't
    allow any of the specified permissions in the access object. If the result is FAIL, the specified policy might allow
    some or all of the permissions in the access object."""

    message: Optional[str] = UNSET
    """The message indicating whether the specified access is allowed."""

    reasons: Optional[list[ReasonSummary]] = UNSET
    """A description of the reasoning of the result."""


class CheckAccessNotGrantedResponseDict(TypedDict):
    result: NotRequired[str]
    message: NotRequired[str]
    reasons: NotRequired[list[ReasonSummaryDict]]
