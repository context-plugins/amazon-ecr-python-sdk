from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class ImageTagMutabilityRepository(str, Enum):
    """The tag mutability setting for the repository."""

    MUTABLE = "MUTABLE"
    IMMUTABLE = "IMMUTABLE"
    IMMUTABLE_WITH_EXCLUSION = "IMMUTABLE_WITH_EXCLUSION"
    MUTABLE_WITH_EXCLUSION = "MUTABLE_WITH_EXCLUSION"

    __str__ = str.__str__


ImageTagMutabilityRepositoryOrStr: TypeAlias = Annotated[
    ImageTagMutabilityRepository | str, open_enum_validator(ImageTagMutabilityRepository)
]
