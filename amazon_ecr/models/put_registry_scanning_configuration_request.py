from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .enums.scan_type_put_registry_scanning_configuration_request import (
    ScanTypePutRegistryScanningConfigurationRequestOrStr,
)
from .registry_scanning_rule import RegistryScanningRule, RegistryScanningRuleDict


class PutRegistryScanningConfigurationRequest(SdkBaseModel):
    scan_type: Optional[ScanTypePutRegistryScanningConfigurationRequestOrStr] = Field(default=UNSET, alias="scanType")
    """The scanning type to set for the registry. When a registry scanning configuration is not defined, by default the
    BASIC scan type is used. When basic scanning is used, you may specify filters to determine which individual
    repositories, or all repositories, are scanned when new images are pushed to those repositories. Alternatively, you
    can do manual scans of images with basic scanning. When the ENHANCED scan type is set, Amazon Inspector provides
    automated vulnerability scanning. You may choose between continuous scanning or scan on push and you may specify
    filters to determine which individual"""

    rules: Optional[list[RegistryScanningRule]] = UNSET
    """The scanning rules to use for the registry. A scanning rule is used to determine which repository filters are
    used and at what frequency scanning will occur."""


class PutRegistryScanningConfigurationRequestDict(TypedDict):
    scan_type: NotRequired[ScanTypePutRegistryScanningConfigurationRequestOrStr]
    rules: NotRequired[list[RegistryScanningRuleDict]]
