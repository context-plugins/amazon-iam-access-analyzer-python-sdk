from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .s3_access_point_configuration import S3AccessPointConfiguration, S3AccessPointConfigurationDict
from .s3_bucket_acl_grant_configuration import S3BucketAclGrantConfiguration, S3BucketAclGrantConfigurationDict
from .s3_public_access_block_configuration import S3PublicAccessBlockConfiguration, S3PublicAccessBlockConfigurationDict


class S3BucketConfiguration(SdkBaseModel):
    bucket_policy: Optional[str] = Field(default=UNSET, alias="bucketPolicy")
    """The proposed bucket policy for the Amazon S3 bucket."""

    bucket_acl_grants: Optional[list[S3BucketAclGrantConfiguration]] = Field(default=UNSET, alias="bucketAclGrants")
    """The proposed list of ACL grants for the Amazon S3 bucket. You can propose up to 100 ACL grants per bucket. If the
    proposed grant configuration is for an existing bucket, the access preview uses the proposed list of grant
    configurations in place of the existing grants. Otherwise, the access preview uses the existing grants for the
    bucket."""

    bucket_public_access_block: Optional[S3PublicAccessBlockConfiguration] = Field(
        default=UNSET, alias="bucketPublicAccessBlock"
    )
    access_points: Optional[dict[str, S3AccessPointConfiguration]] = Field(default=UNSET, alias="accessPoints")
    """The configuration of Amazon S3 access points or multi-region access points for the bucket. You can propose up to
    10 new access points per bucket."""


class S3BucketConfigurationDict(TypedDict):
    bucket_policy: NotRequired[str]
    bucket_acl_grants: NotRequired[list[S3BucketAclGrantConfigurationDict]]
    bucket_public_access_block: NotRequired[S3PublicAccessBlockConfigurationDict]
    access_points: NotRequired[dict[str, S3AccessPointConfigurationDict]]
