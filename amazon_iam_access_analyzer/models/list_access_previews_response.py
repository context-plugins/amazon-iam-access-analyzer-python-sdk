from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .access_preview_summary import AccessPreviewSummary, AccessPreviewSummaryDict


class ListAccessPreviewsResponse(SdkBaseModel):
    access_previews: list[AccessPreviewSummary] = Field(alias="accessPreviews")
    """A list of access previews retrieved for the analyzer."""

    next_token: Optional[str] = Field(default=UNSET, alias="nextToken")
    """A token used for pagination of results returned."""


class ListAccessPreviewsResponseDict(TypedDict):
    access_previews: list[AccessPreviewSummaryDict]
    next_token: NotRequired[str]
