from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .network_origin_configuration import NetworkOriginConfiguration, NetworkOriginConfigurationDict
from .s3_public_access_block_configuration import S3PublicAccessBlockConfiguration, S3PublicAccessBlockConfigurationDict


class S3AccessPointConfiguration(SdkBaseModel):
    access_point_policy: Optional[str] = Field(default=UNSET, alias="accessPointPolicy")
    """The access point or multi-region access point policy."""

    public_access_block: Optional[S3PublicAccessBlockConfiguration] = Field(default=UNSET, alias="publicAccessBlock")
    network_origin: Optional[NetworkOriginConfiguration] = Field(default=UNSET, alias="networkOrigin")
    """Exactly one member is set."""


class S3AccessPointConfigurationDict(TypedDict):
    access_point_policy: NotRequired[str]
    public_access_block: NotRequired[S3PublicAccessBlockConfigurationDict]
    network_origin: NotRequired[NetworkOriginConfigurationDict]
