from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .enums.image_status import ImageStatusOrStr
from .enums.tag_status import TagStatusOrStr


class ListImagesFilter(SdkBaseModel):
    tag_status: Optional[TagStatusOrStr] = Field(default=UNSET, alias="tagStatus")
    """The tag status with which to filter your ListImages results."""

    image_status: Optional[ImageStatusOrStr] = Field(default=UNSET, alias="imageStatus")
    """The image status with which to filter your ListImages results. Valid values are ACTIVE, ARCHIVED, and ACTIVATING.
    If not specified, only images with ACTIVE status are returned."""


class ListImagesFilterDict(TypedDict):
    tag_status: NotRequired[TagStatusOrStr]
    image_status: NotRequired[ImageStatusOrStr]
