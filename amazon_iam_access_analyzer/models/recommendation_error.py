from __future__ import annotations

from typing_extensions import TypedDict

from ..core import SdkBaseModel


class RecommendationError(SdkBaseModel):
    code: str
    """The error code for a failed retrieval of a recommendation for a finding."""

    message: str
    """The error message for a failed retrieval of a recommendation for a finding."""


class RecommendationErrorDict(TypedDict):
    code: str
    message: str
