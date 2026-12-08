from __future__ import annotations

from pydantic import Field
from typing_extensions import TypedDict

from ..core import SdkBaseModel
from .archive_rule_summary import ArchiveRuleSummary, ArchiveRuleSummaryDict


class GetArchiveRuleResponse(SdkBaseModel):
    archive_rule: ArchiveRuleSummary = Field(alias="archiveRule")


class GetArchiveRuleResponseDict(TypedDict):
    archive_rule: ArchiveRuleSummaryDict
