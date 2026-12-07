from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel


class CvssScore(SdkBaseModel):
    base_score: Optional[float] = Field(default=UNSET, alias="baseScore")
    """The base CVSS score used for the finding."""

    scoring_vector: Optional[str] = Field(default=UNSET, alias="scoringVector")
    """The vector string of the CVSS score."""

    source: Optional[str] = UNSET
    """The source of the CVSS score."""

    version: Optional[str] = UNSET
    """The version of CVSS used for the score."""


class CvssScoreDict(TypedDict):
    base_score: NotRequired[float]
    scoring_vector: NotRequired[str]
    source: NotRequired[str]
    version: NotRequired[str]
