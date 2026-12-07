from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .registry_scanning_configuration import RegistryScanningConfiguration, RegistryScanningConfigurationDict


class GetRegistryScanningConfigurationResponse(SdkBaseModel):
    registry_id: Optional[str] = Field(default=UNSET, alias="registryId")
    """The registry ID associated with the request."""

    scanning_configuration: Optional[RegistryScanningConfiguration] = Field(
        default=UNSET, alias="scanningConfiguration"
    )


class GetRegistryScanningConfigurationResponseDict(TypedDict):
    registry_id: NotRequired[str]
    scanning_configuration: NotRequired[RegistryScanningConfigurationDict]
