from __future__ import annotations

from typing_extensions import TypedDict

from ..core import SdkBaseModel


class GetAccountSettingRequest(SdkBaseModel):
    name: str
    """The name of the account setting, such as BASIC_SCAN_TYPE_VERSION, REGISTRY_POLICY_SCOPE, or BLOB_MOUNTING."""


class GetAccountSettingRequestDict(TypedDict):
    name: str
