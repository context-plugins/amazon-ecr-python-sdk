from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .enums.scan_type import ScanTypeOrStr
from .registry_scanning_rule import RegistryScanningRule, RegistryScanningRuleDict


class RegistryScanningConfiguration(SdkBaseModel):
    scan_type: Optional[ScanTypeOrStr] = Field(default=UNSET, alias="scanType")
    """The type of scanning configured for the registry."""

    rules: Optional[list[RegistryScanningRule]] = UNSET
    """The scanning rules associated with the registry."""


class RegistryScanningConfigurationDict(TypedDict):
    scan_type: NotRequired[ScanTypeOrStr]
    rules: NotRequired[list[RegistryScanningRuleDict]]
