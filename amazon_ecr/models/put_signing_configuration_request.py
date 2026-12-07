from __future__ import annotations

from pydantic import Field
from typing_extensions import TypedDict

from ..core import SdkBaseModel
from .signing_configuration import SigningConfiguration, SigningConfigurationDict


class PutSigningConfigurationRequest(SdkBaseModel):
    signing_configuration: SigningConfiguration = Field(alias="signingConfiguration")


class PutSigningConfigurationRequestDict(TypedDict):
    signing_configuration: SigningConfigurationDict
