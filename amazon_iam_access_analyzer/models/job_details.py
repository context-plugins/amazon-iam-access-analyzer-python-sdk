from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, RFC3339DateTime, SdkBaseModel
from .job_error import JobError, JobErrorDict


class JobDetails(SdkBaseModel):
    job_id: str = Field(alias="jobId")
    """The JobId that is returned by the StartPolicyGeneration operation. The JobId can be used with GetGeneratedPolicy
    to retrieve the generated policies or used with CancelPolicyGeneration to cancel the policy generation request."""

    status: str
    """The status of the job request."""

    started_on: RFC3339DateTime = Field(alias="startedOn")
    """A timestamp of when the job was started."""

    completed_on: Optional[RFC3339DateTime] = Field(default=UNSET, alias="completedOn")
    """A timestamp of when the job was completed."""

    job_error: Optional[JobError] = Field(default=UNSET, alias="jobError")


class JobDetailsDict(TypedDict):
    job_id: str
    status: str
    started_on: RFC3339DateTime
    completed_on: NotRequired[RFC3339DateTime]
    job_error: NotRequired[JobErrorDict]
