from __future__ import annotations

from pydantic import Field
from typing_extensions import TypedDict

from ..core import SdkBaseModel


class PolicyCheckNoNewAccessRequest(SdkBaseModel):
    new_policy_document: str = Field(alias="newPolicyDocument")
    """The JSON policy document to use as the content for the updated policy."""

    existing_policy_document: str = Field(alias="existingPolicyDocument")
    """The JSON policy document to use as the content for the existing policy."""

    policy_type: str = Field(alias="policyType")
    """The type of policy to compare. Identity policies grant permissions to IAM principals. Identity policies include
    managed and inline policies for IAM roles, users, and groups. Resource policies grant permissions on Amazon Web
    Services resources. Resource policies include trust policies for IAM roles and bucket policies for Amazon S3
    buckets. You can provide a generic input such as identity policy or resource policy or a specific input such as
    managed policy or Amazon S3 bucket policy."""


class PolicyCheckNoNewAccessRequestDict(TypedDict):
    new_policy_document: str
    existing_policy_document: str
    policy_type: str
