from __future__ import annotations

from pydantic import Field
from typing_extensions import TypedDict

from ..core import SdkBaseModel
from .access import Access, AccessDict


class PolicyCheckAccessNotGrantedRequest(SdkBaseModel):
    policy_document: str = Field(alias="policyDocument")
    """The JSON policy document to use as the content for the policy."""

    access: list[Access]
    """An access object containing the permissions that shouldn't be granted by the specified policy. If only actions
    are specified, IAM Access Analyzer checks for access to peform at least one of the actions on any resource in the
    policy. If only resources are specified, then IAM Access Analyzer checks for access to perform any action on at
    least one of the resources. If both actions and resources are specified, IAM Access Analyzer checks for access to
    perform at least one of the specified actions on at least one of the specified resources."""

    policy_type: str = Field(alias="policyType")
    """The type of policy. Identity policies grant permissions to IAM principals. Identity policies include managed and
    inline policies for IAM roles, users, and groups. Resource policies grant permissions on Amazon Web Services
    resources. Resource policies include trust policies for IAM roles and bucket policies for Amazon S3 buckets."""


class PolicyCheckAccessNotGrantedRequestDict(TypedDict):
    policy_document: str
    access: list[AccessDict]
    policy_type: str
