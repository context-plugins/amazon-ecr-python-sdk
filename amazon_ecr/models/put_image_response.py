from __future__ import annotations

from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .image import Image, ImageDict


class PutImageResponse(SdkBaseModel):
    image: Optional[Image] = UNSET


class PutImageResponseDict(TypedDict):
    image: NotRequired[ImageDict]
