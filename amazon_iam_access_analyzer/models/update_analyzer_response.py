from __future__ import annotations

from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .analyzer_configuration import AnalyzerConfiguration, AnalyzerConfigurationDict


class UpdateAnalyzerResponse(SdkBaseModel):
    configuration: Optional[AnalyzerConfiguration] = UNSET
    """Exactly one member is set."""


class UpdateAnalyzerResponseDict(TypedDict):
    configuration: NotRequired[AnalyzerConfigurationDict]
