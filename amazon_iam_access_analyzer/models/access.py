from __future__ import annotations

from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel


class Access(SdkBaseModel):
    actions: Optional[list[str]] = UNSET
    """A list of actions for the access permissions. Any strings that can be used as an action in an IAM policy can be
    used in the list of actions to check."""

    resources: Optional[list[str]] = UNSET
    """A list of resources for the access permissions. Any strings that can be used as an Amazon Resource Name (ARN) in
    an IAM policy can be used in the list of resources to check. You can only use a wildcard in the portion of the ARN
    that specifies the resource ID."""


class AccessDict(TypedDict):
    actions: NotRequired[list[str]]
    resources: NotRequired[list[str]]
