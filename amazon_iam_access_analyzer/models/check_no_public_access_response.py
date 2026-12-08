from __future__ import annotations

from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .reason_summary import ReasonSummary, ReasonSummaryDict


class CheckNoPublicAccessResponse(SdkBaseModel):
    result: Optional[str] = UNSET
    """The result of the check for public access to the specified resource type. If the result is PASS, the policy
    doesn't allow public access to the specified resource type. If the result is FAIL, the policy might allow public
    access to the specified resource type."""

    message: Optional[str] = UNSET
    """The message indicating whether the specified policy allows public access to resources."""

    reasons: Optional[list[ReasonSummary]] = UNSET
    """A list of reasons why the specified resource policy grants public access for the resource type."""


class CheckNoPublicAccessResponseDict(TypedDict):
    result: NotRequired[str]
    message: NotRequired[str]
    reasons: NotRequired[list[ReasonSummaryDict]]
