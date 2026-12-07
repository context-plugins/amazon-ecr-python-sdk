from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .repository_scanning_configuration import RepositoryScanningConfiguration, RepositoryScanningConfigurationDict
from .repository_scanning_configuration_failure import (
    RepositoryScanningConfigurationFailure,
    RepositoryScanningConfigurationFailureDict,
)


class BatchGetRepositoryScanningConfigurationResponse(SdkBaseModel):
    scanning_configurations: Optional[list[RepositoryScanningConfiguration]] = Field(
        default=UNSET, alias="scanningConfigurations"
    )
    """The scanning configuration for the requested repositories."""

    failures: Optional[list[RepositoryScanningConfigurationFailure]] = UNSET
    """Any failures associated with the call."""


class BatchGetRepositoryScanningConfigurationResponseDict(TypedDict):
    scanning_configurations: NotRequired[list[RepositoryScanningConfigurationDict]]
    failures: NotRequired[list[RepositoryScanningConfigurationFailureDict]]
