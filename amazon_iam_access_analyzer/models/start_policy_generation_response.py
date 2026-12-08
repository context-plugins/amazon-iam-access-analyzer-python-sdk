from __future__ import annotations

from pydantic import Field
from typing_extensions import TypedDict

from ..core import SdkBaseModel


class StartPolicyGenerationResponse(SdkBaseModel):
    job_id: str = Field(alias="jobId")
    """The JobId that is returned by the StartPolicyGeneration operation. The JobId can be used with GetGeneratedPolicy
    to retrieve the generated policies or used with CancelPolicyGeneration to cancel the policy generation request."""


class StartPolicyGenerationResponseDict(TypedDict):
    job_id: str
