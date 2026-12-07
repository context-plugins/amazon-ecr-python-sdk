from __future__ import annotations

from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel


class ApiEcrPublicInvalidParameterException(SdkBaseModel):
    message: Optional[str] = UNSET


class ApiEcrPublicInvalidParameterExceptionDict(TypedDict):
    message: NotRequired[str]
