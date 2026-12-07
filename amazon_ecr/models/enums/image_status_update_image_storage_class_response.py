from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class ImageStatusUpdateImageStorageClassResponse(str, Enum):
    """The current status of the image after the call to UpdateImageStorageClass is complete. Valid values are ACTIVE,
    ARCHIVED, and ACTIVATING."""

    ACTIVE = "ACTIVE"
    ARCHIVED = "ARCHIVED"
    ACTIVATING = "ACTIVATING"

    __str__ = str.__str__


ImageStatusUpdateImageStorageClassResponseOrStr: TypeAlias = Annotated[
    ImageStatusUpdateImageStorageClassResponse | str, open_enum_validator(ImageStatusUpdateImageStorageClassResponse)
]
