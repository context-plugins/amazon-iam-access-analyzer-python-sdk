from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel


class EfsFileSystemConfiguration(SdkBaseModel):
    file_system_policy: Optional[str] = Field(default=UNSET, alias="fileSystemPolicy")
    """The JSON policy definition to apply to the Amazon EFS file system. For more information on the elements that make
    up a file system policy, see Amazon EFS Resource-based policies."""


class EfsFileSystemConfigurationDict(TypedDict):
    file_system_policy: NotRequired[str]
