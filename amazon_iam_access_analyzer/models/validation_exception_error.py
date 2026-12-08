from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .validation_exception_field import ValidationExceptionField, ValidationExceptionFieldDict


class ValidationExceptionError(SdkBaseModel):
    message: str
    reason: str
    """The reason for the exception."""

    field_list: Optional[list[ValidationExceptionField]] = Field(default=UNSET, alias="fieldList")
    """A list of fields that didn't validate."""


class ValidationExceptionErrorDict(TypedDict):
    message: str
    reason: str
    field_list: NotRequired[list[ValidationExceptionFieldDict]]
