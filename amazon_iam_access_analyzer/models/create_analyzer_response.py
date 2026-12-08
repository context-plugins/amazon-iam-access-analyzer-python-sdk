from __future__ import annotations

from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel


class CreateAnalyzerResponse(SdkBaseModel):
    arn: Optional[str] = UNSET
    """The ARN of the analyzer that was created by the request."""


class CreateAnalyzerResponseDict(TypedDict):
    arn: NotRequired[str]
