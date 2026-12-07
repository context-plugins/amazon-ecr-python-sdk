from __future__ import annotations

from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .cvss_score_details import CvssScoreDetails, CvssScoreDetailsDict


class ScoreDetails(SdkBaseModel):
    cvss: Optional[CvssScoreDetails] = UNSET


class ScoreDetailsDict(TypedDict):
    cvss: NotRequired[CvssScoreDetailsDict]
