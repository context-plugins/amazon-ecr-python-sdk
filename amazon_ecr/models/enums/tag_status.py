from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class TagStatus(str, Enum):
    """The tag status with which to filter your ListImages results."""

    TAGGED = "TAGGED"
    UNTAGGED = "UNTAGGED"
    ANY = "ANY"

    __str__ = str.__str__


TagStatusOrStr: TypeAlias = Annotated[TagStatus | str, open_enum_validator(TagStatus)]
