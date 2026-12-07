from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class ScanType(str, Enum):
    """The type of scanning configured for the registry."""

    BASIC = "BASIC"
    ENHANCED = "ENHANCED"

    __str__ = str.__str__


ScanTypeOrStr: TypeAlias = Annotated[ScanType | str, open_enum_validator(ScanType)]
