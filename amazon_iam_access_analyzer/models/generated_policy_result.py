from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .generated_policy import GeneratedPolicy, GeneratedPolicyDict
from .generated_policy_properties import GeneratedPolicyProperties, GeneratedPolicyPropertiesDict


class GeneratedPolicyResult(SdkBaseModel):
    properties: GeneratedPolicyProperties
    generated_policies: Optional[list[GeneratedPolicy]] = Field(default=UNSET, alias="generatedPolicies")
    """The text to use as the content for the new policy. The policy is created using the CreatePolicy action."""


class GeneratedPolicyResultDict(TypedDict):
    properties: GeneratedPolicyPropertiesDict
    generated_policies: NotRequired[list[GeneratedPolicyDict]]
