from __future__ import annotations

from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel


class ExclusionAlreadyExistsException(SdkBaseModel):
    message: Optional[str] = UNSET


class ExclusionAlreadyExistsExceptionDict(TypedDict):
    message: NotRequired[str]
