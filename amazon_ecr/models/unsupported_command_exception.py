from __future__ import annotations

from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel


class UnsupportedCommandException(SdkBaseModel):
    message: Optional[str] = UNSET


class UnsupportedCommandExceptionDict(TypedDict):
    message: NotRequired[str]
