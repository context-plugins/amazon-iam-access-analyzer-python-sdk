from __future__ import annotations

from pydantic import Field
from typing_extensions import TypedDict

from ..core import SdkBaseModel


class VpcConfiguration(SdkBaseModel):
    vpc_id: str = Field(alias="vpcId")
    """If this field is specified, this access point will only allow connections from the specified VPC ID."""


class VpcConfigurationDict(TypedDict):
    vpc_id: str
