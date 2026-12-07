from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel


class DeleteRegistryPolicyResponse(SdkBaseModel):
    registry_id: Optional[str] = Field(default=UNSET, alias="registryId")
    """The registry ID associated with the request."""

    policy_text: Optional[str] = Field(default=UNSET, alias="policyText")
    """The contents of the registry permissions policy that was deleted."""


class DeleteRegistryPolicyResponseDict(TypedDict):
    registry_id: NotRequired[str]
    policy_text: NotRequired[str]
