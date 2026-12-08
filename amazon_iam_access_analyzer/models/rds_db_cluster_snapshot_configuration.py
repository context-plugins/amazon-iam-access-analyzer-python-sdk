from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .rds_db_cluster_snapshot_attribute_value import (
    RdsDbClusterSnapshotAttributeValue,
    RdsDbClusterSnapshotAttributeValueDict,
)


class RdsDbClusterSnapshotConfiguration(SdkBaseModel):
    attributes: Optional[dict[str, RdsDbClusterSnapshotAttributeValue]] = UNSET
    """The names and values of manual DB cluster snapshot attributes. Manual DB cluster snapshot attributes are used to
    authorize other Amazon Web Services accounts to restore a manual DB cluster snapshot. The only valid value for
    AttributeName for the attribute map is restore"""

    kms_key_id: Optional[str] = Field(default=UNSET, alias="kmsKeyId")
    """The KMS key identifier for an encrypted Amazon RDS DB cluster snapshot. The KMS key identifier is the key ARN,
    key ID, alias ARN, or alias name for the KMS key. If the configuration is for an existing Amazon RDS DB cluster
    snapshot and you do not specify the kmsKeyId, or you specify an empty string, then the access preview uses the
    existing kmsKeyId of the snapshot. If the access preview is for a new resource and you do not specify the specify
    the kmsKeyId, then the access preview considers the snapshot as unencrypted."""


class RdsDbClusterSnapshotConfigurationDict(TypedDict):
    attributes: NotRequired[dict[str, RdsDbClusterSnapshotAttributeValueDict]]
    kms_key_id: NotRequired[str]
