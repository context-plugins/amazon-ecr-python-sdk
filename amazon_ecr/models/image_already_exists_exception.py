from __future__ import annotations

from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel


class ImageAlreadyExistsException(SdkBaseModel):
    message: Optional[str] = UNSET
    """The error message associated with the exception."""


class ImageAlreadyExistsExceptionDict(TypedDict):
    message: NotRequired[str]
