from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .dynamodb_stream_configuration import DynamodbStreamConfiguration, DynamodbStreamConfigurationDict
from .dynamodb_table_configuration import DynamodbTableConfiguration, DynamodbTableConfigurationDict
from .ebs_snapshot_configuration import EbsSnapshotConfiguration, EbsSnapshotConfigurationDict
from .ecr_repository_configuration import EcrRepositoryConfiguration, EcrRepositoryConfigurationDict
from .efs_file_system_configuration import EfsFileSystemConfiguration, EfsFileSystemConfigurationDict
from .iam_role_configuration import IamRoleConfiguration, IamRoleConfigurationDict
from .kms_key_configuration import KmsKeyConfiguration, KmsKeyConfigurationDict
from .rds_db_cluster_snapshot_configuration import (
    RdsDbClusterSnapshotConfiguration,
    RdsDbClusterSnapshotConfigurationDict,
)
from .rds_db_snapshot_configuration import RdsDbSnapshotConfiguration, RdsDbSnapshotConfigurationDict
from .s3_bucket_configuration import S3BucketConfiguration, S3BucketConfigurationDict
from .s3_express_directory_bucket_configuration import (
    S3ExpressDirectoryBucketConfiguration,
    S3ExpressDirectoryBucketConfigurationDict,
)
from .secrets_manager_secret_configuration import (
    SecretsManagerSecretConfiguration,
    SecretsManagerSecretConfigurationDict,
)
from .sns_topic_configuration import SnsTopicConfiguration, SnsTopicConfigurationDict
from .sqs_queue_configuration import SqsQueueConfiguration, SqsQueueConfigurationDict


class Configuration(SdkBaseModel):
    """Exactly one member is set."""

    ebs_snapshot: Optional[EbsSnapshotConfiguration] = Field(default=UNSET, alias="ebsSnapshot")
    ecr_repository: Optional[EcrRepositoryConfiguration] = Field(default=UNSET, alias="ecrRepository")
    iam_role: Optional[IamRoleConfiguration] = Field(default=UNSET, alias="iamRole")
    efs_file_system: Optional[EfsFileSystemConfiguration] = Field(default=UNSET, alias="efsFileSystem")
    kms_key: Optional[KmsKeyConfiguration] = Field(default=UNSET, alias="kmsKey")
    rds_db_cluster_snapshot: Optional[RdsDbClusterSnapshotConfiguration] = Field(
        default=UNSET, alias="rdsDbClusterSnapshot"
    )
    rds_db_snapshot: Optional[RdsDbSnapshotConfiguration] = Field(default=UNSET, alias="rdsDbSnapshot")
    secrets_manager_secret: Optional[SecretsManagerSecretConfiguration] = Field(
        default=UNSET, alias="secretsManagerSecret"
    )
    s3_bucket: Optional[S3BucketConfiguration] = Field(default=UNSET, alias="s3Bucket")
    sns_topic: Optional[SnsTopicConfiguration] = Field(default=UNSET, alias="snsTopic")
    sqs_queue: Optional[SqsQueueConfiguration] = Field(default=UNSET, alias="sqsQueue")
    s3_express_directory_bucket: Optional[S3ExpressDirectoryBucketConfiguration] = Field(
        default=UNSET, alias="s3ExpressDirectoryBucket"
    )
    dynamodb_stream: Optional[DynamodbStreamConfiguration] = Field(default=UNSET, alias="dynamodbStream")
    dynamodb_table: Optional[DynamodbTableConfiguration] = Field(default=UNSET, alias="dynamodbTable")


class ConfigurationDict(TypedDict):
    ebs_snapshot: NotRequired[EbsSnapshotConfigurationDict]
    ecr_repository: NotRequired[EcrRepositoryConfigurationDict]
    iam_role: NotRequired[IamRoleConfigurationDict]
    efs_file_system: NotRequired[EfsFileSystemConfigurationDict]
    kms_key: NotRequired[KmsKeyConfigurationDict]
    rds_db_cluster_snapshot: NotRequired[RdsDbClusterSnapshotConfigurationDict]
    rds_db_snapshot: NotRequired[RdsDbSnapshotConfigurationDict]
    secrets_manager_secret: NotRequired[SecretsManagerSecretConfigurationDict]
    s3_bucket: NotRequired[S3BucketConfigurationDict]
    sns_topic: NotRequired[SnsTopicConfigurationDict]
    sqs_queue: NotRequired[SqsQueueConfigurationDict]
    s3_express_directory_bucket: NotRequired[S3ExpressDirectoryBucketConfigurationDict]
    dynamodb_stream: NotRequired[DynamodbStreamConfigurationDict]
    dynamodb_table: NotRequired[DynamodbTableConfigurationDict]
