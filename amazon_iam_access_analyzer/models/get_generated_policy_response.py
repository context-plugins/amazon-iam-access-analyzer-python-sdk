from __future__ import annotations

from pydantic import Field
from typing_extensions import TypedDict

from ..core import SdkBaseModel
from .generated_policy_result import GeneratedPolicyResult, GeneratedPolicyResultDict
from .job_details import JobDetails, JobDetailsDict


class GetGeneratedPolicyResponse(SdkBaseModel):
    job_details: JobDetails = Field(alias="jobDetails")
    generated_policy_result: GeneratedPolicyResult = Field(alias="generatedPolicyResult")


class GetGeneratedPolicyResponseDict(TypedDict):
    job_details: JobDetailsDict
    generated_policy_result: GeneratedPolicyResultDict
