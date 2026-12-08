from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, RFC3339DateTime, SdkBaseModel
from .finding_source import FindingSource, FindingSourceDict


class AccessPreviewFinding(SdkBaseModel):
    id: str
    """The ID of the access preview finding. This ID uniquely identifies the element in the list of access preview
    findings and is not related to the finding ID in Access Analyzer."""

    existing_finding_id: Optional[str] = Field(default=UNSET, alias="existingFindingId")
    """The existing ID of the finding in IAM Access Analyzer, provided only for existing findings."""

    existing_finding_status: Optional[str] = Field(default=UNSET, alias="existingFindingStatus")
    """The existing status of the finding, provided only for existing findings."""

    principal: Optional[dict[str, str]] = UNSET
    """The external principal that has access to a resource within the zone of trust."""

    action: Optional[list[str]] = UNSET
    """The action in the analyzed policy statement that an external principal has permission to perform."""

    condition: Optional[dict[str, str]] = UNSET
    """The condition in the analyzed policy statement that resulted in a finding."""

    resource: Optional[str] = UNSET
    """The resource that an external principal has access to. This is the resource associated with the access
    preview."""

    is_public: Optional[bool] = Field(default=UNSET, alias="isPublic")
    """Indicates whether the policy that generated the finding allows public access to the resource."""

    resource_type: str = Field(alias="resourceType")
    """The type of the resource that can be accessed in the finding."""

    created_at: RFC3339DateTime = Field(alias="createdAt")
    """The time at which the access preview finding was created."""

    change_type: str = Field(alias="changeType")
    """Provides context on how the access preview finding compares to existing access identified in IAM Access Analyzer.
    New - The finding is for newly-introduced access. Unchanged - The preview finding is an existing finding that would
    remain unchanged. Changed - The preview finding is an existing finding with a change in status. For example, a
    Changed finding with preview status Resolved and existing status Active indicates the existing Active finding would
    become Resolved as a result of the proposed permissions change."""

    status: str
    """The preview status of the finding. This is what the status of the finding would be after permissions deployment.
    For example, a Changed finding with preview status Resolved and existing status Active indicates the existing Active
    finding would become Resolved as a result of the proposed permissions change."""

    resource_owner_account: str = Field(alias="resourceOwnerAccount")
    """The Amazon Web Services account ID that owns the resource. For most Amazon Web Services resources, the owning
    account is the account in which the resource was created."""

    error: Optional[str] = UNSET
    """An error."""

    sources: Optional[list[FindingSource]] = UNSET
    """The sources of the finding. This indicates how the access that generated the finding is granted. It is populated
    for Amazon S3 bucket findings."""

    resource_control_policy_restriction: Optional[str] = Field(default=UNSET, alias="resourceControlPolicyRestriction")
    """The type of restriction applied to the finding by the resource owner with an Organizations resource control
    policy (RCP)."""


class AccessPreviewFindingDict(TypedDict):
    id: str
    existing_finding_id: NotRequired[str]
    existing_finding_status: NotRequired[str]
    principal: NotRequired[dict[str, str]]
    action: NotRequired[list[str]]
    condition: NotRequired[dict[str, str]]
    resource: NotRequired[str]
    is_public: NotRequired[bool]
    resource_type: str
    created_at: RFC3339DateTime
    change_type: str
    status: str
    resource_owner_account: str
    error: NotRequired[str]
    sources: NotRequired[list[FindingSourceDict]]
    resource_control_policy_restriction: NotRequired[str]
