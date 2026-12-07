from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class TargetStorageClassTransitioningImageTotalCount(str, Enum):
    """The target storage class."""

    ARCHIVE = "ARCHIVE"

    __str__ = str.__str__


TargetStorageClassTransitioningImageTotalCountOrStr: TypeAlias = Annotated[
    TargetStorageClassTransitioningImageTotalCount | str,
    open_enum_validator(TargetStorageClassTransitioningImageTotalCount),
]
