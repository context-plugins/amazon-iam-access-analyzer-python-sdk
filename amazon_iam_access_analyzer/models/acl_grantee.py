from __future__ import annotations

from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel


class AclGrantee(SdkBaseModel):
    """Exactly one member is set."""

    id: Optional[str] = UNSET
    """The value specified is the canonical user ID of an Amazon Web Services account."""

    uri: Optional[str] = UNSET
    """Used for granting permissions to a predefined group."""


class AclGranteeDict(TypedDict):
    id: NotRequired[str]
    uri: NotRequired[str]
