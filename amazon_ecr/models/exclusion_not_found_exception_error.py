from __future__ import annotations

from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel


class ExclusionNotFoundExceptionError(SdkBaseModel):
    message: Optional[str] = UNSET


class ExclusionNotFoundExceptionErrorDict(TypedDict):
    message: NotRequired[str]
