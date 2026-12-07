from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class ScanFrequency(str, Enum):
    """The scan frequency for the repository."""

    SCAN_ON_PUSH = "SCAN_ON_PUSH"
    CONTINUOUS_SCAN = "CONTINUOUS_SCAN"
    MANUAL = "MANUAL"

    __str__ = str.__str__


ScanFrequencyOrStr: TypeAlias = Annotated[ScanFrequency | str, open_enum_validator(ScanFrequency)]
