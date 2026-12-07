from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel


class GetAuthorizationTokenRequest(SdkBaseModel):
    registry_ids: Optional[list[str]] = Field(default=UNSET, alias="registryIds")
    """A list of Amazon Web Services account IDs that are associated with the registries for which to get
    AuthorizationData objects. If you do not specify a registry, the default registry is assumed."""


class GetAuthorizationTokenRequestDict(TypedDict):
    registry_ids: NotRequired[list[str]]
