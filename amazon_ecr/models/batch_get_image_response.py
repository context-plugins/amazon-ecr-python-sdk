from __future__ import annotations

from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .image import Image, ImageDict
from .image_failure import ImageFailure, ImageFailureDict


class BatchGetImageResponse(SdkBaseModel):
    images: Optional[list[Image]] = UNSET
    """A list of image objects corresponding to the image references in the request."""

    failures: Optional[list[ImageFailure]] = UNSET
    """Any failures associated with the call."""


class BatchGetImageResponseDict(TypedDict):
    images: NotRequired[list[ImageDict]]
    failures: NotRequired[list[ImageFailureDict]]
