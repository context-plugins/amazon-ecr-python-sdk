from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class TargetStorageClassUpdateImageStorageClassRequest(str, Enum):
    """The target storage class for the image."""

    STANDARD = "STANDARD"
    ARCHIVE = "ARCHIVE"

    __str__ = str.__str__


TargetStorageClassUpdateImageStorageClassRequestOrStr: TypeAlias = Annotated[
    TargetStorageClassUpdateImageStorageClassRequest | str,
    open_enum_validator(TargetStorageClassUpdateImageStorageClassRequest),
]
