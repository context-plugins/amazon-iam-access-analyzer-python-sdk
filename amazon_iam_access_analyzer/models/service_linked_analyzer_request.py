from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .analyzer_configuration import AnalyzerConfiguration, AnalyzerConfigurationDict
from .inline_archive_rule import InlineArchiveRule, InlineArchiveRuleDict


class ServiceLinkedAnalyzerRequest(SdkBaseModel):
    type_: str = Field(alias="type")
    """The type of analyzer to create. Valid values are ACCOUNT_UNUSED_ACCESS and ORGANIZATION_UNUSED_ACCESS."""

    archive_rules: Optional[list[InlineArchiveRule]] = Field(default=UNSET, alias="archiveRules")
    """Specifies the archive rules to add for the analyzer. Archive rules automatically archive findings that meet the
    criteria you define for the rule."""

    client_token: Optional[str] = Field(default=UNSET, alias="clientToken")
    """A client token."""

    configuration: Optional[AnalyzerConfiguration] = UNSET
    """Exactly one member is set."""


class ServiceLinkedAnalyzerRequestDict(TypedDict):
    type_: str
    archive_rules: NotRequired[list[InlineArchiveRuleDict]]
    client_token: NotRequired[str]
    configuration: NotRequired[AnalyzerConfigurationDict]
