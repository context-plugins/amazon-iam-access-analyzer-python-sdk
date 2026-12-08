from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .access_preview_finding import AccessPreviewFinding, AccessPreviewFindingDict


class ListAccessPreviewFindingsResponse(SdkBaseModel):
    findings: list[AccessPreviewFinding]
    """A list of access preview findings that match the specified filter criteria."""

    next_token: Optional[str] = Field(default=UNSET, alias="nextToken")
    """A token used for pagination of results returned."""


class ListAccessPreviewFindingsResponseDict(TypedDict):
    findings: list[AccessPreviewFindingDict]
    next_token: NotRequired[str]
