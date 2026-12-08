from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel


class IamRoleConfiguration(SdkBaseModel):
    trust_policy: Optional[str] = Field(default=UNSET, alias="trustPolicy")
    """The proposed trust policy for the IAM role."""


class IamRoleConfigurationDict(TypedDict):
    trust_policy: NotRequired[str]
