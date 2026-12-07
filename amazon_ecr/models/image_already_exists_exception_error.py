from __future__ import annotations

from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel


class ImageAlreadyExistsExceptionError(SdkBaseModel):
    message: Optional[str] = UNSET
    """The error message associated with the exception."""


class ImageAlreadyExistsExceptionErrorDict(TypedDict):
    message: NotRequired[str]
