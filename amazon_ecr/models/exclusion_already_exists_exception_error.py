from __future__ import annotations

from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel


class ExclusionAlreadyExistsExceptionError(SdkBaseModel):
    message: Optional[str] = UNSET


class ExclusionAlreadyExistsExceptionErrorDict(TypedDict):
    message: NotRequired[str]
