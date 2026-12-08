from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel


class RdsDbSnapshotAttributeValue(SdkBaseModel):
    """Exactly one member is set."""

    account_ids: Optional[list[str]] = Field(default=UNSET, alias="accountIds")
    """The Amazon Web Services account IDs that have access to the manual Amazon RDS DB snapshot. If the value all is
    specified, then the Amazon RDS DB snapshot is public and can be copied or restored by all Amazon Web Services
    accounts. If the configuration is for an existing Amazon RDS DB snapshot and you do not specify the accountIds in
    RdsDbSnapshotAttributeValue, then the access preview uses the existing shared accountIds for the snapshot. If the
    access preview is for a new resource and you do not specify the specify the accountIds in
    RdsDbSnapshotAttributeValue, then the access preview consider"""


class RdsDbSnapshotAttributeValueDict(TypedDict):
    account_ids: NotRequired[list[str]]
