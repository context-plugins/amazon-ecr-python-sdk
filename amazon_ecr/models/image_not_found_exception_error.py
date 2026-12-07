from __future__ import annotations

from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel


class ImageNotFoundExceptionError(SdkBaseModel):
    message: Optional[str] = UNSET


class ImageNotFoundExceptionErrorDict(TypedDict):
    message: NotRequired[str]
