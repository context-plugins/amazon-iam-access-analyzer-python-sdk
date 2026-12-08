from __future__ import annotations

from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel


class CreateServiceLinkedAnalyzerResponse(SdkBaseModel):
    arn: Optional[str] = UNSET
    """The ARN of the service-linked analyzer that was created by the request. The analyzer name follows the format
    _AccessAnalyzerFor{ServiceName}-{Id} where Id is a randomly generated identifier."""


class CreateServiceLinkedAnalyzerResponseDict(TypedDict):
    arn: NotRequired[str]
