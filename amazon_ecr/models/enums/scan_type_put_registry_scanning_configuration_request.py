from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class ScanTypePutRegistryScanningConfigurationRequest(str, Enum):
    """The scanning type to set for the registry. When a registry scanning configuration is not defined, by default the
    BASIC scan type is used. When basic scanning is used, you may specify filters to determine which individual
    repositories, or all repositories, are scanned when new images are pushed to those repositories. Alternatively, you
    can do manual scans of images with basic scanning. When the ENHANCED scan type is set, Amazon Inspector provides
    automated vulnerability scanning. You may choose between continuous scanning or scan on push and you may specify
    filters to determine which individual"""

    BASIC = "BASIC"
    ENHANCED = "ENHANCED"

    __str__ = str.__str__


ScanTypePutRegistryScanningConfigurationRequestOrStr: TypeAlias = Annotated[
    ScanTypePutRegistryScanningConfigurationRequest | str,
    open_enum_validator(ScanTypePutRegistryScanningConfigurationRequest),
]
