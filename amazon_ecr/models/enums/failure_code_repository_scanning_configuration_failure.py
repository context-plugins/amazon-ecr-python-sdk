from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class FailureCodeRepositoryScanningConfigurationFailure(str, Enum):
    """The failure code."""

    REPOSITORY_NOT_FOUND = "REPOSITORY_NOT_FOUND"

    __str__ = str.__str__


FailureCodeRepositoryScanningConfigurationFailureOrStr: TypeAlias = Annotated[
    FailureCodeRepositoryScanningConfigurationFailure | str,
    open_enum_validator(FailureCodeRepositoryScanningConfigurationFailure),
]
