from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .archive_rule_summary import ArchiveRuleSummary, ArchiveRuleSummaryDict


class ListArchiveRulesResponse(SdkBaseModel):
    archive_rules: list[ArchiveRuleSummary] = Field(alias="archiveRules")
    """A list of archive rules created for the specified analyzer."""

    next_token: Optional[str] = Field(default=UNSET, alias="nextToken")
    """A token used for pagination of results returned."""


class ListArchiveRulesResponseDict(TypedDict):
    archive_rules: list[ArchiveRuleSummaryDict]
    next_token: NotRequired[str]
