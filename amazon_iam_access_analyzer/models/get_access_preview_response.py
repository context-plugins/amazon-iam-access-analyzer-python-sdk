from __future__ import annotations

from pydantic import Field
from typing_extensions import TypedDict

from ..core import SdkBaseModel
from .access_preview import AccessPreview, AccessPreviewDict


class GetAccessPreviewResponse(SdkBaseModel):
    access_preview: AccessPreview = Field(alias="accessPreview")


class GetAccessPreviewResponseDict(TypedDict):
    access_preview: AccessPreviewDict
