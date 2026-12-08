from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .finding_source import FindingSource, FindingSourceDict


class InternalAccessDetails(SdkBaseModel):
    action: Optional[list[str]] = UNSET
    """The action in the analyzed policy statement that has internal access permission to use."""

    condition: Optional[dict[str, str]] = UNSET
    """The condition in the analyzed policy statement that resulted in an internal access finding."""

    principal: Optional[dict[str, str]] = UNSET
    """The principal that has access to a resource within the internal environment."""

    principal_owner_account: Optional[str] = Field(default=UNSET, alias="principalOwnerAccount")
    """The Amazon Web Services account ID that owns the principal identified in the internal access finding."""

    access_type: Optional[str] = Field(default=UNSET, alias="accessType")
    """The type of internal access identified in the finding. This indicates how the access is granted within your
    Amazon Web Services environment."""

    principal_type: Optional[str] = Field(default=UNSET, alias="principalType")
    """The type of principal identified in the internal access finding, such as IAM role or IAM user."""

    sources: Optional[list[FindingSource]] = UNSET
    """The sources of the internal access finding. This indicates how the access that generated the finding is granted
    within your Amazon Web Services environment."""

    resource_control_policy_restriction: Optional[str] = Field(default=UNSET, alias="resourceControlPolicyRestriction")
    """The type of restriction applied to the finding by the resource owner with an Organizations resource control
    policy (RCP). APPLICABLE: There is an RCP present in the organization but IAM Access Analyzer does not include it in
    the evaluation of effective permissions. For example, if s3:DeleteObject is blocked by the RCP and the restriction
    is APPLICABLE, then s3:DeleteObject would still be included in the list of actions for the finding. Only applicable
    to internal access findings with the account as the zone of trust. FAILED_TO_EVALUATE_RCP: There was an error
    evaluating the RCP. NOT_APPLICABLE"""

    service_control_policy_restriction: Optional[str] = Field(default=UNSET, alias="serviceControlPolicyRestriction")
    """The type of restriction applied to the finding by an Organizations service control policy (SCP). APPLICABLE:
    There is an SCP present in the organization but IAM Access Analyzer does not include it in the evaluation of
    effective permissions. Only applicable to internal access findings with the account as the zone of trust.
    FAILED_TO_EVALUATE_SCP: There was an error evaluating the SCP. NOT_APPLICABLE: There was no SCP present in the
    organization. For internal access findings with the account as the zone of trust, NOT_APPLICABLE could also indicate
    that there was no SCP applicable to the principa"""


class InternalAccessDetailsDict(TypedDict):
    action: NotRequired[list[str]]
    condition: NotRequired[dict[str, str]]
    principal: NotRequired[dict[str, str]]
    principal_owner_account: NotRequired[str]
    access_type: NotRequired[str]
    principal_type: NotRequired[str]
    sources: NotRequired[list[FindingSourceDict]]
    resource_control_policy_restriction: NotRequired[str]
    service_control_policy_restriction: NotRequired[str]
