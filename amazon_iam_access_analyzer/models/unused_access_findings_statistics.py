from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .finding_aggregation_account_details import FindingAggregationAccountDetails, FindingAggregationAccountDetailsDict
from .unused_access_type_statistics import UnusedAccessTypeStatistics, UnusedAccessTypeStatisticsDict


class UnusedAccessFindingsStatistics(SdkBaseModel):
    unused_access_type_statistics: Optional[list[UnusedAccessTypeStatistics]] = Field(
        default=UNSET, alias="unusedAccessTypeStatistics"
    )
    """A list of details about the total number of findings for each type of unused access for the analyzer."""

    top_accounts: Optional[list[FindingAggregationAccountDetails]] = Field(default=UNSET, alias="topAccounts")
    """A list of one to ten Amazon Web Services accounts that have the most active findings for the unused access
    analyzer."""

    total_active_findings: Optional[int] = Field(default=UNSET, alias="totalActiveFindings")
    """The total number of active findings for the unused access analyzer."""

    total_archived_findings: Optional[int] = Field(default=UNSET, alias="totalArchivedFindings")
    """The total number of archived findings for the unused access analyzer."""

    total_resolved_findings: Optional[int] = Field(default=UNSET, alias="totalResolvedFindings")
    """The total number of resolved findings for the unused access analyzer."""


class UnusedAccessFindingsStatisticsDict(TypedDict):
    unused_access_type_statistics: NotRequired[list[UnusedAccessTypeStatisticsDict]]
    top_accounts: NotRequired[list[FindingAggregationAccountDetailsDict]]
    total_active_findings: NotRequired[int]
    total_archived_findings: NotRequired[int]
    total_resolved_findings: NotRequired[int]
