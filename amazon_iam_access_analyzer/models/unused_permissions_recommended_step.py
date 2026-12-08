from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, RFC3339DateTime, SdkBaseModel


class UnusedPermissionsRecommendedStep(SdkBaseModel):
    policy_updated_at: Optional[RFC3339DateTime] = Field(default=UNSET, alias="policyUpdatedAt")
    """The time at which the existing policy for the unused permissions finding was last updated."""

    recommended_action: str = Field(alias="recommendedAction")
    """A recommendation of whether to create or detach a policy for an unused permissions finding."""

    recommended_policy: Optional[str] = Field(default=UNSET, alias="recommendedPolicy")
    """If the recommended action for the unused permissions finding is to replace the existing policy, the contents of
    the recommended policy to replace the policy specified in the existingPolicyId field."""

    existing_policy_id: Optional[str] = Field(default=UNSET, alias="existingPolicyId")
    """If the recommended action for the unused permissions finding is to detach a policy, the ID of an existing policy
    to be detached."""


class UnusedPermissionsRecommendedStepDict(TypedDict):
    policy_updated_at: NotRequired[RFC3339DateTime]
    recommended_action: str
    recommended_policy: NotRequired[str]
    existing_policy_id: NotRequired[str]
