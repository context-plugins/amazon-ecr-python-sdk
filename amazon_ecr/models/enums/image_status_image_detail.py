from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class ImageStatusImageDetail(str, Enum):
    """The current status of the image."""

    ACTIVE = "ACTIVE"
    ARCHIVED = "ARCHIVED"
    ACTIVATING = "ACTIVATING"

    __str__ = str.__str__


ImageStatusImageDetailOrStr: TypeAlias = Annotated[
    ImageStatusImageDetail | str, open_enum_validator(ImageStatusImageDetail)
]
