from __future__ import annotations

from pydantic import Field
from typing_extensions import TypedDict

from ..core import SdkBaseModel


class PolicyGenerationDetails(SdkBaseModel):
    principal_arn: str = Field(alias="principalArn")
    """The ARN of the IAM entity (user or role) for which you are generating a policy."""


class PolicyGenerationDetailsDict(TypedDict):
    principal_arn: str
