from __future__ import annotations

from typing import Any

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .vpc_configuration import VpcConfiguration, VpcConfigurationDict


class NetworkOriginConfiguration(SdkBaseModel):
    """Exactly one member is set."""

    vpc_configuration: Optional[VpcConfiguration] = Field(default=UNSET, alias="vpcConfiguration")
    internet_configuration: Optional[dict[str, Any]] = Field(default=UNSET, alias="internetConfiguration")


class NetworkOriginConfigurationDict(TypedDict):
    vpc_configuration: NotRequired[VpcConfigurationDict]
    internet_configuration: NotRequired[dict[str, Any]]
