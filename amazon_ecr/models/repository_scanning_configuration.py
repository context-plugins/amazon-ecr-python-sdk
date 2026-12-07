from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .enums.scan_frequency import ScanFrequencyOrStr
from .scanning_repository_filter import ScanningRepositoryFilter, ScanningRepositoryFilterDict


class RepositoryScanningConfiguration(SdkBaseModel):
    repository_arn: Optional[str] = Field(default=UNSET, alias="repositoryArn")
    """The ARN of the repository."""

    repository_name: Optional[str] = Field(default=UNSET, alias="repositoryName")
    """The name of the repository."""

    scan_on_push: Optional[bool] = Field(default=UNSET, alias="scanOnPush")
    """Whether or not scan on push is configured for the repository."""

    scan_frequency: Optional[ScanFrequencyOrStr] = Field(default=UNSET, alias="scanFrequency")
    """The scan frequency for the repository."""

    applied_scan_filters: Optional[list[ScanningRepositoryFilter]] = Field(default=UNSET, alias="appliedScanFilters")
    """The scan filters applied to the repository."""


class RepositoryScanningConfigurationDict(TypedDict):
    repository_arn: NotRequired[str]
    repository_name: NotRequired[str]
    scan_on_push: NotRequired[bool]
    scan_frequency: NotRequired[ScanFrequencyOrStr]
    applied_scan_filters: NotRequired[list[ScanningRepositoryFilterDict]]
