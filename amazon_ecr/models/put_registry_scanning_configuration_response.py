from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .registry_scanning_configuration import RegistryScanningConfiguration, RegistryScanningConfigurationDict


class PutRegistryScanningConfigurationResponse(SdkBaseModel):
    registry_scanning_configuration: Optional[RegistryScanningConfiguration] = Field(
        default=UNSET, alias="registryScanningConfiguration"
    )


class PutRegistryScanningConfigurationResponseDict(TypedDict):
    registry_scanning_configuration: NotRequired[RegistryScanningConfigurationDict]
