from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .external_access_details import ExternalAccessDetails, ExternalAccessDetailsDict
from .internal_access_details import InternalAccessDetails, InternalAccessDetailsDict
from .unused_iam_role_details import UnusedIamRoleDetails, UnusedIamRoleDetailsDict
from .unused_iam_user_access_key_details import UnusedIamUserAccessKeyDetails, UnusedIamUserAccessKeyDetailsDict
from .unused_iam_user_password_details import UnusedIamUserPasswordDetails, UnusedIamUserPasswordDetailsDict
from .unused_permission_details import UnusedPermissionDetails, UnusedPermissionDetailsDict


class FindingDetails(SdkBaseModel):
    """Exactly one member is set."""

    internal_access_details: Optional[InternalAccessDetails] = Field(default=UNSET, alias="internalAccessDetails")
    external_access_details: Optional[ExternalAccessDetails] = Field(default=UNSET, alias="externalAccessDetails")
    unused_permission_details: Optional[UnusedPermissionDetails] = Field(default=UNSET, alias="unusedPermissionDetails")
    unused_iam_user_access_key_details: Optional[UnusedIamUserAccessKeyDetails] = Field(
        default=UNSET, alias="unusedIamUserAccessKeyDetails"
    )
    unused_iam_role_details: Optional[UnusedIamRoleDetails] = Field(default=UNSET, alias="unusedIamRoleDetails")
    unused_iam_user_password_details: Optional[UnusedIamUserPasswordDetails] = Field(
        default=UNSET, alias="unusedIamUserPasswordDetails"
    )


class FindingDetailsDict(TypedDict):
    internal_access_details: NotRequired[InternalAccessDetailsDict]
    external_access_details: NotRequired[ExternalAccessDetailsDict]
    unused_permission_details: NotRequired[UnusedPermissionDetailsDict]
    unused_iam_user_access_key_details: NotRequired[UnusedIamUserAccessKeyDetailsDict]
    unused_iam_role_details: NotRequired[UnusedIamRoleDetailsDict]
    unused_iam_user_password_details: NotRequired[UnusedIamUserPasswordDetailsDict]
