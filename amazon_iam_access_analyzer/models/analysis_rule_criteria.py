from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel


class AnalysisRuleCriteria(SdkBaseModel):
    account_ids: Optional[list[str]] = Field(default=UNSET, alias="accountIds")
    """A list of Amazon Web Services account IDs to apply to the analysis rule criteria. The accounts cannot include the
    organization analyzer owner account. Account IDs can only be applied to the analysis rule criteria for
    organization-level analyzers. The list cannot include more than 2,000 account IDs."""

    resource_tags: Optional[list[str]] = Field(default=UNSET, alias="resourceTags")
    """An array of key-value pairs to match for your resources. You can use the set of Unicode letters, digits,
    whitespace, _, ., /, =, +, and -. For the tag key, you can specify a value that is 1 to 128 characters in length and
    cannot be prefixed with aws:. For the tag value, you can specify a value that is 0 to 256 characters in length. If
    the specified tag value is 0 characters, the rule is applied to all principals with the specified tag key."""


class AnalysisRuleCriteriaDict(TypedDict):
    account_ids: NotRequired[list[str]]
    resource_tags: NotRequired[list[str]]
