from __future__ import annotations

from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel


class PutAccountSettingResponse(SdkBaseModel):
    name: Optional[str] = UNSET
    """Retrieves the name of the account setting."""

    value: Optional[str] = UNSET
    """Retrieves the value of the specified account setting."""


class PutAccountSettingResponseDict(TypedDict):
    name: NotRequired[str]
    value: NotRequired[str]
