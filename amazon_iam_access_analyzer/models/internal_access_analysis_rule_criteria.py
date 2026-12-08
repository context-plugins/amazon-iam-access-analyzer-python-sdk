from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel


class InternalAccessAnalysisRuleCriteria(SdkBaseModel):
    account_ids: Optional[list[str]] = Field(default=UNSET, alias="accountIds")
    """A list of Amazon Web Services account IDs to apply to the internal access analysis rule criteria. Account IDs can
    only be applied to the analysis rule criteria for organization-level analyzers."""

    resource_types: Optional[list[str]] = Field(default=UNSET, alias="resourceTypes")
    """A list of resource types to apply to the internal access analysis rule criteria. The analyzer will only generate
    findings for resources of these types. These resource types are currently supported for internal access analyzers:
    AWS::S3::Bucket AWS::RDS::DBSnapshot AWS::RDS::DBClusterSnapshot AWS::S3Express::DirectoryBucket
    AWS::DynamoDB::Table AWS::DynamoDB::Stream"""

    resource_arns: Optional[list[str]] = Field(default=UNSET, alias="resourceArns")
    """A list of resource ARNs to apply to the internal access analysis rule criteria. The analyzer will only generate
    findings for resources that match these ARNs."""


class InternalAccessAnalysisRuleCriteriaDict(TypedDict):
    account_ids: NotRequired[list[str]]
    resource_types: NotRequired[list[str]]
    resource_arns: NotRequired[list[str]]
