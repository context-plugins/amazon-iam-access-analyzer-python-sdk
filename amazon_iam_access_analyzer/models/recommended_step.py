from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .unused_permissions_recommended_step import UnusedPermissionsRecommendedStep, UnusedPermissionsRecommendedStepDict


class RecommendedStep(SdkBaseModel):
    """Exactly one member is set."""

    unused_permissions_recommended_step: Optional[UnusedPermissionsRecommendedStep] = Field(
        default=UNSET, alias="unusedPermissionsRecommendedStep"
    )


class RecommendedStepDict(TypedDict):
    unused_permissions_recommended_step: NotRequired[UnusedPermissionsRecommendedStepDict]
