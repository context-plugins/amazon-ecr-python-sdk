from __future__ import annotations

from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel


class UnsupportedCommandExceptionError(SdkBaseModel):
    message: Optional[str] = UNSET


class UnsupportedCommandExceptionErrorDict(TypedDict):
    message: NotRequired[str]
