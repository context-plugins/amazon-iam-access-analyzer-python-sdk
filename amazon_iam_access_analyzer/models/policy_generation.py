from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, RFC3339DateTime, SdkBaseModel


class PolicyGeneration(SdkBaseModel):
    job_id: str = Field(alias="jobId")
    """The JobId that is returned by the StartPolicyGeneration operation. The JobId can be used with GetGeneratedPolicy
    to retrieve the generated policies or used with CancelPolicyGeneration to cancel the policy generation request."""

    principal_arn: str = Field(alias="principalArn")
    """The ARN of the IAM entity (user or role) for which you are generating a policy."""

    status: str
    """The status of the policy generation request."""

    started_on: RFC3339DateTime = Field(alias="startedOn")
    """A timestamp of when the policy generation started."""

    completed_on: Optional[RFC3339DateTime] = Field(default=UNSET, alias="completedOn")
    """A timestamp of when the policy generation was completed."""


class PolicyGenerationDict(TypedDict):
    job_id: str
    principal_arn: str
    status: str
    started_on: RFC3339DateTime
    completed_on: NotRequired[RFC3339DateTime]
