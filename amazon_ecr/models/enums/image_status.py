from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class ImageStatus(str, Enum):
    """The image status with which to filter your ListImages results. Valid values are ACTIVE, ARCHIVED, and ACTIVATING.
    If not specified, only images with ACTIVE status are returned."""

    ACTIVE = "ACTIVE"
    ARCHIVED = "ARCHIVED"
    ACTIVATING = "ACTIVATING"
    ANY = "ANY"

    __str__ = str.__str__


ImageStatusOrStr: TypeAlias = Annotated[ImageStatus | str, open_enum_validator(ImageStatus)]
