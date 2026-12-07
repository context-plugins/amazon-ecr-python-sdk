from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class ScanFrequencyRegistryScanningRule(str, Enum):
    """The frequency that scans are performed at for a private registry. When the ENHANCED scan type is specified, the
    supported scan frequencies are CONTINUOUS_SCAN and SCAN_ON_PUSH. When the BASIC scan type is specified, the
    SCAN_ON_PUSH scan frequency is supported. If scan on push is not specified, then the MANUAL scan frequency is set by
    default."""

    SCAN_ON_PUSH = "SCAN_ON_PUSH"
    CONTINUOUS_SCAN = "CONTINUOUS_SCAN"
    MANUAL = "MANUAL"

    __str__ = str.__str__


ScanFrequencyRegistryScanningRuleOrStr: TypeAlias = Annotated[
    ScanFrequencyRegistryScanningRule | str, open_enum_validator(ScanFrequencyRegistryScanningRule)
]
