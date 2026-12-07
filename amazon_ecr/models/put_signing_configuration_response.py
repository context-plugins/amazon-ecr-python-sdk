from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .signing_configuration import SigningConfiguration, SigningConfigurationDict


class PutSigningConfigurationResponse(SdkBaseModel):
    signing_configuration: Optional[SigningConfiguration] = Field(default=UNSET, alias="signingConfiguration")


class PutSigningConfigurationResponseDict(TypedDict):
    signing_configuration: NotRequired[SigningConfigurationDict]
