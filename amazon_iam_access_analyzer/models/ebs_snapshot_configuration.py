from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel


class EbsSnapshotConfiguration(SdkBaseModel):
    user_ids: Optional[list[str]] = Field(default=UNSET, alias="userIds")
    """The IDs of the Amazon Web Services accounts that have access to the Amazon EBS volume snapshot. If the
    configuration is for an existing Amazon EBS volume snapshot and you do not specify the userIds, then the access
    preview uses the existing shared userIds for the snapshot. If the access preview is for a new resource and you do
    not specify the userIds, then the access preview considers the snapshot without any userIds. To propose deletion of
    existing shared accountIds, you can specify an empty list for userIds."""

    groups: Optional[list[str]] = UNSET
    """The groups that have access to the Amazon EBS volume snapshot. If the value all is specified, then the Amazon EBS
    volume snapshot is public. If the configuration is for an existing Amazon EBS volume snapshot and you do not specify
    the groups, then the access preview uses the existing shared groups for the snapshot. If the access preview is for a
    new resource and you do not specify the groups, then the access preview considers the snapshot without any groups.
    To propose deletion of existing shared groups, you can specify an empty list for groups."""

    kms_key_id: Optional[str] = Field(default=UNSET, alias="kmsKeyId")
    """The KMS key identifier for an encrypted Amazon EBS volume snapshot. The KMS key identifier is the key ARN, key
    ID, alias ARN, or alias name for the KMS key. If the configuration is for an existing Amazon EBS volume snapshot and
    you do not specify the kmsKeyId, or you specify an empty string, then the access preview uses the existing kmsKeyId
    of the snapshot. If the access preview is for a new resource and you do not specify the kmsKeyId, the access preview
    considers the snapshot as unencrypted."""


class EbsSnapshotConfigurationDict(TypedDict):
    user_ids: NotRequired[list[str]]
    groups: NotRequired[list[str]]
    kms_key_id: NotRequired[str]
