from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .kms_grant_configuration import KmsGrantConfiguration, KmsGrantConfigurationDict


class KmsKeyConfiguration(SdkBaseModel):
    key_policies: Optional[dict[str, str]] = Field(default=UNSET, alias="keyPolicies")
    """Resource policy configuration for the KMS key. The only valid value for the name of the key policy is default.
    For more information, see Default key policy."""

    grants: Optional[list[KmsGrantConfiguration]] = UNSET
    """A list of proposed grant configurations for the KMS key. If the proposed grant configuration is for an existing
    key, the access preview uses the proposed list of grant configurations in place of the existing grants. Otherwise,
    the access preview uses the existing grants for the key."""


class KmsKeyConfigurationDict(TypedDict):
    key_policies: NotRequired[dict[str, str]]
    grants: NotRequired[list[KmsGrantConfigurationDict]]
