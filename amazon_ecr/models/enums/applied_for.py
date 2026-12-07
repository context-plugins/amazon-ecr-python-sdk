from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class AppliedFor(str, Enum):
    REPLICATION = "REPLICATION"
    PULL_THROUGH_CACHE = "PULL_THROUGH_CACHE"
    CREATE_ON_PUSH = "CREATE_ON_PUSH"

    __str__ = str.__str__


AppliedForOrStr: TypeAlias = Annotated[AppliedFor | str, open_enum_validator(AppliedFor)]
