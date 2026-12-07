from __future__ import annotations

from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel


class GetAccountSettingResponse(SdkBaseModel):
    name: Optional[str] = UNSET
    """Retrieves the name of the account setting."""

    value: Optional[str] = UNSET
    """The setting value for the setting name. Valid value for basic scan type: AWS_NATIVE. Valid values for registry
    policy scope: V2. Valid values for blob mounting: ENABLED or DISABLED."""


class GetAccountSettingResponseDict(TypedDict):
    name: NotRequired[str]
    value: NotRequired[str]
