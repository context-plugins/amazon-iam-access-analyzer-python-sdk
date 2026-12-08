from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .validate_policy_finding import ValidatePolicyFinding, ValidatePolicyFindingDict


class ValidatePolicyResponse(SdkBaseModel):
    findings: list[ValidatePolicyFinding]
    """The list of findings in a policy returned by IAM Access Analyzer based on its suite of policy checks."""

    next_token: Optional[str] = Field(default=UNSET, alias="nextToken")
    """A token used for pagination of results returned."""


class ValidatePolicyResponseDict(TypedDict):
    findings: list[ValidatePolicyFindingDict]
    next_token: NotRequired[str]
