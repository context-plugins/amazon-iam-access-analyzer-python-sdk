from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .analyzer_configuration import AnalyzerConfiguration, AnalyzerConfigurationDict
from .inline_archive_rule import InlineArchiveRule, InlineArchiveRuleDict


class AnalyzerRequest(SdkBaseModel):
    analyzer_name: str = Field(alias="analyzerName")
    """The name of the analyzer to create."""

    type_: str = Field(alias="type")
    """The type of analyzer to create. You can create only one analyzer per account per Region. You can create up to 5
    analyzers per organization per Region."""

    archive_rules: Optional[list[InlineArchiveRule]] = Field(default=UNSET, alias="archiveRules")
    """Specifies the archive rules to add for the analyzer. Archive rules automatically archive findings that meet the
    criteria you define for the rule."""

    tags: Optional[dict[str, str]] = UNSET
    """An array of key-value pairs to apply to the analyzer. You can use the set of Unicode letters, digits, whitespace,
    _, ., /, =, +, and -. For the tag key, you can specify a value that is 1 to 128 characters in length and cannot be
    prefixed with aws:. For the tag value, you can specify a value that is 0 to 256 characters in length."""

    client_token: Optional[str] = Field(default=UNSET, alias="clientToken")
    """A client token."""

    configuration: Optional[AnalyzerConfiguration] = UNSET
    """Exactly one member is set."""


class AnalyzerRequestDict(TypedDict):
    analyzer_name: str
    type_: str
    archive_rules: NotRequired[list[InlineArchiveRuleDict]]
    tags: NotRequired[dict[str, str]]
    client_token: NotRequired[str]
    configuration: NotRequired[AnalyzerConfigurationDict]
