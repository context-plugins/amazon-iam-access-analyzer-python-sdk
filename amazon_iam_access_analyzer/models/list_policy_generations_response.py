from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .policy_generation import PolicyGeneration, PolicyGenerationDict


class ListPolicyGenerationsResponse(SdkBaseModel):
    policy_generations: list[PolicyGeneration] = Field(alias="policyGenerations")
    """A PolicyGeneration object that contains details about the generated policy."""

    next_token: Optional[str] = Field(default=UNSET, alias="nextToken")
    """A token used for pagination of results returned."""


class ListPolicyGenerationsResponseDict(TypedDict):
    policy_generations: list[PolicyGenerationDict]
    next_token: NotRequired[str]
