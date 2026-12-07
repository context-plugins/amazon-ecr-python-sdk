from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .cvss_score_adjustment import CvssScoreAdjustment, CvssScoreAdjustmentDict


class CvssScoreDetails(SdkBaseModel):
    adjustments: Optional[list[CvssScoreAdjustment]] = UNSET
    """An object that contains details about adjustment Amazon Inspector made to the CVSS score."""

    score: Optional[float] = UNSET
    """The CVSS score."""

    score_source: Optional[str] = Field(default=UNSET, alias="scoreSource")
    """The source for the CVSS score."""

    scoring_vector: Optional[str] = Field(default=UNSET, alias="scoringVector")
    """The vector for the CVSS score."""

    version: Optional[str] = UNSET
    """The CVSS version used in scoring."""


class CvssScoreDetailsDict(TypedDict):
    adjustments: NotRequired[list[CvssScoreAdjustmentDict]]
    score: NotRequired[float]
    score_source: NotRequired[str]
    scoring_vector: NotRequired[str]
    version: NotRequired[str]
