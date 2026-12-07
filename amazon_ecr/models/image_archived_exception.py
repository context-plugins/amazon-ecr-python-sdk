from __future__ import annotations

from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel


class ImageArchivedException(SdkBaseModel):
    message: Optional[str] = UNSET


class ImageArchivedExceptionDict(TypedDict):
    message: NotRequired[str]
