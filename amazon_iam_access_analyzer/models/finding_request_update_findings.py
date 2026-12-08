from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel


class FindingRequestUpdateFindings(SdkBaseModel):
    analyzer_arn: str = Field(alias="analyzerArn")
    """The ARN of the analyzer that generated the findings to update."""

    status: str
    """The state represents the action to take to update the finding Status. Use ARCHIVE to change an Active finding to
    an Archived finding. Use ACTIVE to change an Archived finding to an Active finding."""

    ids: Optional[list[str]] = UNSET
    """The IDs of the findings to update."""

    resource_arn: Optional[str] = Field(default=UNSET, alias="resourceArn")
    """The ARN of the resource identified in the finding."""

    client_token: Optional[str] = Field(default=UNSET, alias="clientToken")
    """A client token."""


class FindingRequestUpdateFindingsDict(TypedDict):
    analyzer_arn: str
    status: str
    ids: NotRequired[list[str]]
    resource_arn: NotRequired[str]
    client_token: NotRequired[str]
