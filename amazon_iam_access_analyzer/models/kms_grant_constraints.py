from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel


class KmsGrantConstraints(SdkBaseModel):
    encryption_context_equals: Optional[dict[str, str]] = Field(default=UNSET, alias="encryptionContextEquals")
    """A list of key-value pairs that must match the encryption context in the cryptographic operation request. The
    grant allows the operation only when the encryption context in the request is the same as the encryption context
    specified in this constraint."""

    encryption_context_subset: Optional[dict[str, str]] = Field(default=UNSET, alias="encryptionContextSubset")
    """A list of key-value pairs that must be included in the encryption context of the cryptographic operation request.
    The grant allows the cryptographic operation only when the encryption context in the request includes the key-value
    pairs specified in this constraint, although it can include additional key-value pairs."""


class KmsGrantConstraintsDict(TypedDict):
    encryption_context_equals: NotRequired[dict[str, str]]
    encryption_context_subset: NotRequired[dict[str, str]]
