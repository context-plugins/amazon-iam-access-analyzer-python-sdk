from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel


class EcrRepositoryConfiguration(SdkBaseModel):
    repository_policy: Optional[str] = Field(default=UNSET, alias="repositoryPolicy")
    """The JSON repository policy text to apply to the Amazon ECR repository. For more information, see Private
    repository policy examples in the Amazon ECR User Guide."""


class EcrRepositoryConfigurationDict(TypedDict):
    repository_policy: NotRequired[str]
