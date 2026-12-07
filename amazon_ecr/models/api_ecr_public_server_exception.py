from __future__ import annotations

from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel


class ApiEcrPublicServerException(SdkBaseModel):
    message: Optional[str] = UNSET


class ApiEcrPublicServerExceptionDict(TypedDict):
    message: NotRequired[str]
