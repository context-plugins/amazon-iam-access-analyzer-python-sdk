from __future__ import annotations

from pydantic import Field
from typing_extensions import TypedDict

from ..core import SdkBaseModel
from .location import Location, LocationDict


class ValidatePolicyFinding(SdkBaseModel):
    finding_details: str = Field(alias="findingDetails")
    """A localized message that explains the finding and provides guidance on how to address it."""

    finding_type: str = Field(alias="findingType")
    """The impact of the finding. Security warnings report when the policy allows access that we consider overly
    permissive. Errors report when a part of the policy is not functional. Warnings report non-security issues when a
    policy does not conform to policy writing best practices. Suggestions recommend stylistic improvements in the policy
    that do not impact access."""

    issue_code: str = Field(alias="issueCode")
    """The issue code provides an identifier of the issue associated with this finding."""

    learn_more_link: str = Field(alias="learnMoreLink")
    """A link to additional documentation about the type of finding."""

    locations: list[Location]
    """The list of locations in the policy document that are related to the finding. The issue code provides a summary
    of an issue identified by the finding."""


class ValidatePolicyFindingDict(TypedDict):
    finding_details: str
    finding_type: str
    issue_code: str
    learn_more_link: str
    locations: list[LocationDict]
