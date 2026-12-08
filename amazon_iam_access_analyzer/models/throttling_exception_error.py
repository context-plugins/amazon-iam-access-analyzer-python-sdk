from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel


class ThrottlingExceptionError(SdkBaseModel):
    message: str
    retry_after_seconds: Optional[int] = Field(default=UNSET, alias="retryAfterSeconds")
    """The seconds to wait to retry."""


class ThrottlingExceptionErrorDict(TypedDict):
    message: str
    retry_after_seconds: NotRequired[int]
