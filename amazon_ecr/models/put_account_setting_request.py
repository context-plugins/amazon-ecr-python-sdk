from __future__ import annotations

from typing_extensions import TypedDict

from ..core import SdkBaseModel


class PutAccountSettingRequest(SdkBaseModel):
    name: str
    """The name of the account setting, such as BASIC_SCAN_TYPE_VERSION, REGISTRY_POLICY_SCOPE, or BLOB_MOUNTING."""

    value: str
    """Setting value that is specified. Valid value for basic scan type: AWS_NATIVE. Valid values for registry policy
    scope: V2. Valid values for blob mounting: ENABLED or DISABLED."""


class PutAccountSettingRequestDict(TypedDict):
    name: str
    value: str
