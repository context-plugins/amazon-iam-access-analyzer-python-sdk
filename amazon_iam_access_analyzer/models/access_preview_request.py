from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .configuration import Configuration, ConfigurationDict


class AccessPreviewRequest(SdkBaseModel):
    analyzer_arn: str = Field(alias="analyzerArn")
    """The ARN of the account analyzer used to generate the access preview. You can only create an access preview for
    analyzers with an Account type and Active status."""

    configurations: dict[str, Configuration]
    """Access control configuration for your resource that is used to generate the access preview. The access preview
    includes findings for external access allowed to the resource with the proposed access control configuration. The
    configuration must contain exactly one element."""

    client_token: Optional[str] = Field(default=UNSET, alias="clientToken")
    """A client token."""


class AccessPreviewRequestDict(TypedDict):
    analyzer_arn: str
    configurations: dict[str, ConfigurationDict]
    client_token: NotRequired[str]
