from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class StatusExpired(str, Enum):
    """The status of the lifecycle policy preview request."""

    IN_PROGRESS = "IN_PROGRESS"
    COMPLETE = "COMPLETE"
    EXPIRED = "EXPIRED"
    FAILED = "FAILED"

    __str__ = str.__str__


StatusExpiredOrStr: TypeAlias = Annotated[StatusExpired | str, open_enum_validator(StatusExpired)]
