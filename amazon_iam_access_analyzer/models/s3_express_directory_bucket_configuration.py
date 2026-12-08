from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .s3_express_directory_access_point_configuration import (
    S3ExpressDirectoryAccessPointConfiguration,
    S3ExpressDirectoryAccessPointConfigurationDict,
)


class S3ExpressDirectoryBucketConfiguration(SdkBaseModel):
    bucket_policy: Optional[str] = Field(default=UNSET, alias="bucketPolicy")
    """The proposed bucket policy for the Amazon S3 directory bucket."""

    access_points: Optional[dict[str, S3ExpressDirectoryAccessPointConfiguration]] = Field(
        default=UNSET, alias="accessPoints"
    )
    """The proposed access points for the Amazon S3 directory bucket."""


class S3ExpressDirectoryBucketConfigurationDict(TypedDict):
    bucket_policy: NotRequired[str]
    access_points: NotRequired[dict[str, S3ExpressDirectoryAccessPointConfigurationDict]]
