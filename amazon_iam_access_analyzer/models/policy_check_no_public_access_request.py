from __future__ import annotations

from pydantic import Field
from typing_extensions import TypedDict

from ..core import SdkBaseModel


class PolicyCheckNoPublicAccessRequest(SdkBaseModel):
    policy_document: str = Field(alias="policyDocument")
    """The JSON policy document to evaluate for public access."""

    resource_type: str = Field(alias="resourceType")
    """The type of resource to evaluate for public access. For example, to check for public access to Amazon S3 buckets,
    you can choose AWS::S3::Bucket for the resource type. For resource types not supported as valid values, IAM Access
    Analyzer will return an error."""


class PolicyCheckNoPublicAccessRequestDict(TypedDict):
    policy_document: str
    resource_type: str
