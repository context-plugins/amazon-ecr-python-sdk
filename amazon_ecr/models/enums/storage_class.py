from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class StorageClass(str, Enum):
    """The storage class of the image."""

    ARCHIVE = "ARCHIVE"
    STANDARD = "STANDARD"

    __str__ = str.__str__


StorageClassOrStr: TypeAlias = Annotated[StorageClass | str, open_enum_validator(StorageClass)]
