from __future__ import annotations

from typing_extensions import TypedDict

from ..core import SdkBaseModel
from .acl_grantee import AclGrantee, AclGranteeDict


class S3BucketAclGrantConfiguration(SdkBaseModel):
    permission: str
    """The permissions being granted."""

    grantee: AclGrantee
    """Exactly one member is set."""


class S3BucketAclGrantConfigurationDict(TypedDict):
    permission: str
    grantee: AclGranteeDict
