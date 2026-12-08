from __future__ import annotations

from pydantic import Field
from typing_extensions import TypedDict

from ..core import SdkBaseModel


class AnalyzerFindingsStatisticsRequest(SdkBaseModel):
    analyzer_arn: str = Field(alias="analyzerArn")
    """The ARN of the analyzer used to generate the statistics."""


class AnalyzerFindingsStatisticsRequestDict(TypedDict):
    analyzer_arn: str
