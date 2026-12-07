from __future__ import annotations

from pydantic import Field
from typing_extensions import TypedDict

from ..core import SdkBaseModel
from .enums.scan_frequency_registry_scanning_rule import ScanFrequencyRegistryScanningRuleOrStr
from .scanning_repository_filter import ScanningRepositoryFilter, ScanningRepositoryFilterDict


class RegistryScanningRule(SdkBaseModel):
    scan_frequency: ScanFrequencyRegistryScanningRuleOrStr = Field(alias="scanFrequency")
    """The frequency that scans are performed at for a private registry. When the ENHANCED scan type is specified, the
    supported scan frequencies are CONTINUOUS_SCAN and SCAN_ON_PUSH. When the BASIC scan type is specified, the
    SCAN_ON_PUSH scan frequency is supported. If scan on push is not specified, then the MANUAL scan frequency is set by
    default."""

    repository_filters: list[ScanningRepositoryFilter] = Field(alias="repositoryFilters")
    """The repository filters associated with the scanning configuration for a private registry."""


class RegistryScanningRuleDict(TypedDict):
    scan_frequency: ScanFrequencyRegistryScanningRuleOrStr
    repository_filters: list[ScanningRepositoryFilterDict]
