from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class LayerAvailability(str, Enum):
    """The availability status of the image layer."""

    AVAILABLE = "AVAILABLE"
    UNAVAILABLE = "UNAVAILABLE"
    ARCHIVED = "ARCHIVED"

    __str__ = str.__str__


LayerAvailabilityOrStr: TypeAlias = Annotated[LayerAvailability | str, open_enum_validator(LayerAvailability)]
