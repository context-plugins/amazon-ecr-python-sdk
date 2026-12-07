from __future__ import annotations

from pydantic import Field
from typing_extensions import TypedDict

from ..core import SdkBaseModel


class BatchGetRepositoryScanningConfigurationRequest(SdkBaseModel):
    repository_names: list[str] = Field(alias="repositoryNames")
    """One or more repository names to get the scanning configuration for."""


class BatchGetRepositoryScanningConfigurationRequestDict(TypedDict):
    repository_names: list[str]
