from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .internal_access_configuration import InternalAccessConfiguration, InternalAccessConfigurationDict
from .unused_access_configuration import UnusedAccessConfiguration, UnusedAccessConfigurationDict


class AnalyzerConfiguration(SdkBaseModel):
    """Exactly one member is set."""

    unused_access: Optional[UnusedAccessConfiguration] = Field(default=UNSET, alias="unusedAccess")
    internal_access: Optional[InternalAccessConfiguration] = Field(default=UNSET, alias="internalAccess")


class AnalyzerConfigurationDict(TypedDict):
    unused_access: NotRequired[UnusedAccessConfigurationDict]
    internal_access: NotRequired[InternalAccessConfigurationDict]
