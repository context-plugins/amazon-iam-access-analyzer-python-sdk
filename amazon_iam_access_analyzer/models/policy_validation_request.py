from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel


class PolicyValidationRequest(SdkBaseModel):
    locale: Optional[str] = UNSET
    """The locale to use for localizing the findings."""

    policy_document: str = Field(alias="policyDocument")
    """The JSON policy document to use as the content for the policy."""

    policy_type: str = Field(alias="policyType")
    """The type of policy to validate. Identity policies grant permissions to IAM principals. Identity policies include
    managed and inline policies for IAM roles, users, and groups. Resource policies grant permissions on Amazon Web
    Services resources. Resource policies include trust policies for IAM roles and bucket policies for Amazon S3
    buckets. You can provide a generic input such as identity policy or resource policy or a specific input such as
    managed policy or Amazon S3 bucket policy. Service control policies (SCPs) are a type of organization policy
    attached to an Amazon Web Services organizati"""

    validate_policy_resource_type: Optional[str] = Field(default=UNSET, alias="validatePolicyResourceType")
    """The type of resource to attach to your resource policy. Specify a value for the policy validation resource type
    only if the policy type is RESOURCE_POLICY. For example, to validate a resource policy to attach to an Amazon S3
    bucket, you can choose AWS::S3::Bucket for the policy validation resource type. For resource types not supported as
    valid values, IAM Access Analyzer runs policy checks that apply to all resource policies. For example, to validate a
    resource policy to attach to a KMS key, do not specify a value for the policy validation resource type and IAM
    Access Analyzer will run policy"""


class PolicyValidationRequestDict(TypedDict):
    locale: NotRequired[str]
    policy_document: str
    policy_type: str
    validate_policy_resource_type: NotRequired[str]
