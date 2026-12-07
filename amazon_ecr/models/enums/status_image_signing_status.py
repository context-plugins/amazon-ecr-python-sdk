from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class StatusImageSigningStatus(str, Enum):
    """The image's signing status. Possible values are: IN_PROGRESS - Signing is currently in progress. COMPLETE - The
    signature was successfully generated. FAILED - Signing failed. See failureCode and failureReason for details."""

    IN_PROGRESS = "IN_PROGRESS"
    COMPLETE = "COMPLETE"
    FAILED = "FAILED"

    __str__ = str.__str__


StatusImageSigningStatusOrStr: TypeAlias = Annotated[
    StatusImageSigningStatus | str, open_enum_validator(StatusImageSigningStatus)
]
