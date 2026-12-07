from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .transitioning_image_total_count import TransitioningImageTotalCount, TransitioningImageTotalCountDict


class LifecyclePolicyPreviewSummary(SdkBaseModel):
    expiring_image_total_count: Optional[int] = Field(default=UNSET, alias="expiringImageTotalCount")
    """The number of expiring images."""

    transitioning_image_total_counts: Optional[list[TransitioningImageTotalCount]] = Field(
        default=UNSET, alias="transitioningImageTotalCounts"
    )
    """The total count of images that will be transitioned to each storage class. This field is only present if at least
    one image will be transitoned in the summary."""


class LifecyclePolicyPreviewSummaryDict(TypedDict):
    expiring_image_total_count: NotRequired[int]
    transitioning_image_total_counts: NotRequired[list[TransitioningImageTotalCountDict]]
