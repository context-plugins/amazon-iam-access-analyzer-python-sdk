from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, RFC3339DateTime, SdkBaseModel
from .analyzer_configuration import AnalyzerConfiguration, AnalyzerConfigurationDict
from .status_reason import StatusReason, StatusReasonDict


class AnalyzerSummary(SdkBaseModel):
    arn: str
    """The ARN of the analyzer."""

    name: str
    """The name of the analyzer."""

    type_: str = Field(alias="type")
    """The type represents the zone of trust or scope for the analyzer."""

    created_at: RFC3339DateTime = Field(alias="createdAt")
    """A timestamp for the time at which the analyzer was created."""

    last_resource_analyzed: Optional[str] = Field(default=UNSET, alias="lastResourceAnalyzed")
    """The resource that was most recently analyzed by the analyzer."""

    last_resource_analyzed_at: Optional[RFC3339DateTime] = Field(default=UNSET, alias="lastResourceAnalyzedAt")
    """The time at which the most recently analyzed resource was analyzed."""

    tags: Optional[dict[str, str]] = UNSET
    """An array of key-value pairs applied to the analyzer. The key-value pairs consist of the set of Unicode letters,
    digits, whitespace, _, ., /, =, +, and -. The tag key is a value that is 1 to 128 characters in length and cannot be
    prefixed with aws:. The tag value is a value that is 0 to 256 characters in length."""

    status: str
    """The status of the analyzer. An Active analyzer successfully monitors supported resources and generates new
    findings. The analyzer is Disabled when a user action, such as removing trusted access for Identity and Access
    Management Access Analyzer from Organizations, causes the analyzer to stop generating new findings. The status is
    Creating when the analyzer creation is in progress and Failed when the analyzer creation has failed."""

    status_reason: Optional[StatusReason] = Field(default=UNSET, alias="statusReason")
    configuration: Optional[AnalyzerConfiguration] = UNSET
    """Exactly one member is set."""

    managed_by: Optional[str] = Field(default=UNSET, alias="managedBy")
    """The service principal that manages this analyzer (for example, securityhubv2.amazonaws.com). This field is only
    present for service-linked analyzers and is not included for customer-managed analyzers."""


class AnalyzerSummaryDict(TypedDict):
    arn: str
    name: str
    type_: str
    created_at: RFC3339DateTime
    last_resource_analyzed: NotRequired[str]
    last_resource_analyzed_at: NotRequired[RFC3339DateTime]
    tags: NotRequired[dict[str, str]]
    status: str
    status_reason: NotRequired[StatusReasonDict]
    configuration: NotRequired[AnalyzerConfigurationDict]
    managed_by: NotRequired[str]
