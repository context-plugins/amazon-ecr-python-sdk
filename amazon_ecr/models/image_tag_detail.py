from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, RFC3339DateTime, SdkBaseModel
from .referenced_image_detail import ReferencedImageDetail, ReferencedImageDetailDict


class ImageTagDetail(SdkBaseModel):
    image_tag: Optional[str] = Field(default=UNSET, alias="imageTag")
    """The tag that's associated with the image."""

    created_at: Optional[RFC3339DateTime] = Field(default=UNSET, alias="createdAt")
    """The time stamp that indicates when the image tag was created."""

    image_detail: Optional[ReferencedImageDetail] = Field(default=UNSET, alias="imageDetail")


class ImageTagDetailDict(TypedDict):
    image_tag: NotRequired[str]
    created_at: NotRequired[RFC3339DateTime]
    image_detail: NotRequired[ReferencedImageDetailDict]
