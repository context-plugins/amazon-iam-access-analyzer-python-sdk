from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .network_origin_configuration import NetworkOriginConfiguration, NetworkOriginConfigurationDict


class S3ExpressDirectoryAccessPointConfiguration(SdkBaseModel):
    access_point_policy: Optional[str] = Field(default=UNSET, alias="accessPointPolicy")
    """The proposed access point policy for an Amazon S3 directory bucket access point."""

    network_origin: Optional[NetworkOriginConfiguration] = Field(default=UNSET, alias="networkOrigin")
    """Exactly one member is set."""


class S3ExpressDirectoryAccessPointConfigurationDict(TypedDict):
    access_point_policy: NotRequired[str]
    network_origin: NotRequired[NetworkOriginConfigurationDict]
