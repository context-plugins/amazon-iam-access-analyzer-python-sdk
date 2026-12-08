from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .rds_db_snapshot_attribute_value import RdsDbSnapshotAttributeValue, RdsDbSnapshotAttributeValueDict


class RdsDbSnapshotConfiguration(SdkBaseModel):
    attributes: Optional[dict[str, RdsDbSnapshotAttributeValue]] = UNSET
    """The names and values of manual DB snapshot attributes. Manual DB snapshot attributes are used to authorize other
    Amazon Web Services accounts to restore a manual DB snapshot. The only valid value for attributeName for the
    attribute map is restore."""

    kms_key_id: Optional[str] = Field(default=UNSET, alias="kmsKeyId")
    """The KMS key identifier for an encrypted Amazon RDS DB snapshot. The KMS key identifier is the key ARN, key ID,
    alias ARN, or alias name for the KMS key. If the configuration is for an existing Amazon RDS DB snapshot and you do
    not specify the kmsKeyId, or you specify an empty string, then the access preview uses the existing kmsKeyId of the
    snapshot. If the access preview is for a new resource and you do not specify the specify the kmsKeyId, then the
    access preview considers the snapshot as unencrypted."""


class RdsDbSnapshotConfigurationDict(TypedDict):
    attributes: NotRequired[dict[str, RdsDbSnapshotAttributeValueDict]]
    kms_key_id: NotRequired[str]
