from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class TargetStorageClass(str, Enum):
    """The target storage class for the action. This is only present when the type is TRANSITION."""

    ARCHIVE = "ARCHIVE"

    __str__ = str.__str__


TargetStorageClassOrStr: TypeAlias = Annotated[TargetStorageClass | str, open_enum_validator(TargetStorageClass)]
