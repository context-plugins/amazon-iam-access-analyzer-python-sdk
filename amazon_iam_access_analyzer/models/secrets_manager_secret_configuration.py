from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel


class SecretsManagerSecretConfiguration(SdkBaseModel):
    kms_key_id: Optional[str] = Field(default=UNSET, alias="kmsKeyId")
    """The proposed ARN, key ID, or alias of the KMS key."""

    secret_policy: Optional[str] = Field(default=UNSET, alias="secretPolicy")
    """The proposed resource policy defining who can access or manage the secret."""


class SecretsManagerSecretConfigurationDict(TypedDict):
    kms_key_id: NotRequired[str]
    secret_policy: NotRequired[str]
