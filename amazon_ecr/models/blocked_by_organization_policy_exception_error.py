from __future__ import annotations

from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel


class BlockedByOrganizationPolicyExceptionError(SdkBaseModel):
    message: Optional[str] = UNSET


class BlockedByOrganizationPolicyExceptionErrorDict(TypedDict):
    message: NotRequired[str]
