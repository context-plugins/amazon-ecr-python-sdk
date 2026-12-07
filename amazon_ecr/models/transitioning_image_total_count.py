from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .enums.target_storage_class_transitioning_image_total_count import (
    TargetStorageClassTransitioningImageTotalCountOrStr,
)


class TransitioningImageTotalCount(SdkBaseModel):
    target_storage_class: Optional[TargetStorageClassTransitioningImageTotalCountOrStr] = Field(
        default=UNSET, alias="targetStorageClass"
    )
    """The target storage class."""

    image_total_count: Optional[int] = Field(default=UNSET, alias="imageTotalCount")
    """The total number of images transitioning to the storage class."""


class TransitioningImageTotalCountDict(TypedDict):
    target_storage_class: NotRequired[TargetStorageClassTransitioningImageTotalCountOrStr]
    image_total_count: NotRequired[int]
