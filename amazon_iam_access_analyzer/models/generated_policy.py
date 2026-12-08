from __future__ import annotations

from typing_extensions import TypedDict

from ..core import SdkBaseModel


class GeneratedPolicy(SdkBaseModel):
    policy: str
    """The text to use as the content for the new policy. The policy is created using the CreatePolicy action."""


class GeneratedPolicyDict(TypedDict):
    policy: str
