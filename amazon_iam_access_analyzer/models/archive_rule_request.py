from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel


class ArchiveRuleRequest(SdkBaseModel):
    analyzer_arn: str = Field(alias="analyzerArn")
    """The Amazon resource name (ARN) of the analyzer."""

    rule_name: str = Field(alias="ruleName")
    """The name of the rule to apply."""

    client_token: Optional[str] = Field(default=UNSET, alias="clientToken")
    """A client token."""


class ArchiveRuleRequestDict(TypedDict):
    analyzer_arn: str
    rule_name: str
    client_token: NotRequired[str]
