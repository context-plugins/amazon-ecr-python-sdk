from __future__ import annotations

from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel


class ApiEcrPublicServerExceptionError(SdkBaseModel):
    message: Optional[str] = UNSET


class ApiEcrPublicServerExceptionErrorDict(TypedDict):
    message: NotRequired[str]
