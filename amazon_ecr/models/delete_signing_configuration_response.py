from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .signing_configuration import SigningConfiguration, SigningConfigurationDict


class DeleteSigningConfigurationResponse(SdkBaseModel):
    registry_id: Optional[str] = Field(default=UNSET, alias="registryId")
    """The Amazon Web Services account ID associated with the registry."""

    signing_configuration: Optional[SigningConfiguration] = Field(default=UNSET, alias="signingConfiguration")


class DeleteSigningConfigurationResponseDict(TypedDict):
    registry_id: NotRequired[str]
    signing_configuration: NotRequired[SigningConfigurationDict]
