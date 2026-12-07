from __future__ import annotations

from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel


class Recommendation(SdkBaseModel):
    url: Optional[str] = UNSET
    """The URL address to the CVE remediation recommendations."""

    text: Optional[str] = UNSET
    """The recommended course of action to remediate the finding."""


class RecommendationDict(TypedDict):
    url: NotRequired[str]
    text: NotRequired[str]
