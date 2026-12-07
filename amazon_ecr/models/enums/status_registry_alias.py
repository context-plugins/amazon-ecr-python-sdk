from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class StatusRegistryAlias(str, Enum):
    """The status of the registry alias."""

    ACTIVE = "ACTIVE"
    PENDING = "PENDING"
    REJECTED = "REJECTED"

    __str__ = str.__str__


StatusRegistryAliasOrStr: TypeAlias = Annotated[StatusRegistryAlias | str, open_enum_validator(StatusRegistryAlias)]
