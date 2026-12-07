from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .enums.failure_code_repository_scanning_configuration_failure import (
    FailureCodeRepositoryScanningConfigurationFailureOrStr,
)


class RepositoryScanningConfigurationFailure(SdkBaseModel):
    repository_name: Optional[str] = Field(default=UNSET, alias="repositoryName")
    """The name of the repository."""

    failure_code: Optional[FailureCodeRepositoryScanningConfigurationFailureOrStr] = Field(
        default=UNSET, alias="failureCode"
    )
    """The failure code."""

    failure_reason: Optional[str] = Field(default=UNSET, alias="failureReason")
    """The reason for the failure."""


class RepositoryScanningConfigurationFailureDict(TypedDict):
    repository_name: NotRequired[str]
    failure_code: NotRequired[FailureCodeRepositoryScanningConfigurationFailureOrStr]
    failure_reason: NotRequired[str]
