from __future__ import annotations

from pydantic import Field
from typing_extensions import TypedDict

from ..core import SdkBaseModel


class S3PublicAccessBlockConfiguration(SdkBaseModel):
    ignore_public_acls: bool = Field(alias="ignorePublicAcls")
    """Specifies whether Amazon S3 should ignore public ACLs for this bucket and objects in this bucket."""

    restrict_public_buckets: bool = Field(alias="restrictPublicBuckets")
    """Specifies whether Amazon S3 should restrict public bucket policies for this bucket."""


class S3PublicAccessBlockConfigurationDict(TypedDict):
    ignore_public_acls: bool
    restrict_public_buckets: bool
