from __future__ import annotations

from typing_extensions import TypedDict

from ..core import SdkBaseModel


class JobError(SdkBaseModel):
    code: str
    """The job error code."""

    message: str
    """Specific information about the error. For example, which service quota was exceeded or which resource was not
    found."""


class JobErrorDict(TypedDict):
    code: str
    message: str
