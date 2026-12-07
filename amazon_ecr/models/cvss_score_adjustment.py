from __future__ import annotations

from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel


class CvssScoreAdjustment(SdkBaseModel):
    metric: Optional[str] = UNSET
    """The metric used to adjust the CVSS score."""

    reason: Optional[str] = UNSET
    """The reason the CVSS score has been adjustment."""


class CvssScoreAdjustmentDict(TypedDict):
    metric: NotRequired[str]
    reason: NotRequired[str]
