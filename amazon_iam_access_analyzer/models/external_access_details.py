from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .finding_source import FindingSource, FindingSourceDict


class ExternalAccessDetails(SdkBaseModel):
    action: Optional[list[str]] = UNSET
    """The action in the analyzed policy statement that an external principal has permission to use."""

    condition: dict[str, str]
    """The condition in the analyzed policy statement that resulted in an external access finding."""

    is_public: Optional[bool] = Field(default=UNSET, alias="isPublic")
    """Specifies whether the external access finding is public."""

    principal: Optional[dict[str, str]] = UNSET
    """The external principal that has access to a resource within the zone of trust."""

    sources: Optional[list[FindingSource]] = UNSET
    """The sources of the external access finding. This indicates how the access that generated the finding is granted.
    It is populated for Amazon S3 bucket findings."""

    resource_control_policy_restriction: Optional[str] = Field(default=UNSET, alias="resourceControlPolicyRestriction")
    """The type of restriction applied to the finding by the resource owner with an Organizations resource control
    policy (RCP). APPLICABLE: There is an RCP present in the organization but IAM Access Analyzer does not include it in
    the evaluation of effective permissions. For example, if s3:DeleteObject is blocked by the RCP and the restriction
    is APPLICABLE, then s3:DeleteObject would still be included in the list of actions for the finding.
    FAILED_TO_EVALUATE_RCP: There was an error evaluating the RCP. NOT_APPLICABLE: There was no RCP present in the
    organization, or there was no RCP applicable to t"""


class ExternalAccessDetailsDict(TypedDict):
    action: NotRequired[list[str]]
    condition: dict[str, str]
    is_public: NotRequired[bool]
    principal: NotRequired[dict[str, str]]
    sources: NotRequired[list[FindingSourceDict]]
    resource_control_policy_restriction: NotRequired[str]
