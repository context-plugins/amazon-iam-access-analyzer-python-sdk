from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, RFC3339DateTime, SdkBaseModel
from .recommendation_error import RecommendationError, RecommendationErrorDict
from .recommended_step import RecommendedStep, RecommendedStepDict


class GetFindingRecommendationResponse(SdkBaseModel):
    started_at: RFC3339DateTime = Field(alias="startedAt")
    """The time at which the retrieval of the finding recommendation was started."""

    completed_at: Optional[RFC3339DateTime] = Field(default=UNSET, alias="completedAt")
    """The time at which the retrieval of the finding recommendation was completed."""

    next_token: Optional[str] = Field(default=UNSET, alias="nextToken")
    """A token used for pagination of results returned."""

    error: Optional[RecommendationError] = UNSET
    resource_arn: str = Field(alias="resourceArn")
    """The ARN of the resource of the finding."""

    recommended_steps: Optional[list[RecommendedStep]] = Field(default=UNSET, alias="recommendedSteps")
    """A group of recommended steps for the finding."""

    recommendation_type: str = Field(alias="recommendationType")
    """The type of recommendation for the finding."""

    status: str
    """The status of the retrieval of the finding recommendation."""


class GetFindingRecommendationResponseDict(TypedDict):
    started_at: RFC3339DateTime
    completed_at: NotRequired[RFC3339DateTime]
    next_token: NotRequired[str]
    error: NotRequired[RecommendationErrorDict]
    resource_arn: str
    recommended_steps: NotRequired[list[RecommendedStepDict]]
    recommendation_type: str
    status: str
