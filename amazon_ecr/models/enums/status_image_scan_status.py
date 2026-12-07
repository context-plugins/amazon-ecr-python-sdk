from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class StatusImageScanStatus(str, Enum):
    """The current state of an image scan."""

    IN_PROGRESS = "IN_PROGRESS"
    COMPLETE = "COMPLETE"
    FAILED = "FAILED"
    UNSUPPORTED_IMAGE = "UNSUPPORTED_IMAGE"
    ACTIVE = "ACTIVE"
    PENDING = "PENDING"
    SCAN_ELIGIBILITY_EXPIRED = "SCAN_ELIGIBILITY_EXPIRED"
    FINDINGS_UNAVAILABLE = "FINDINGS_UNAVAILABLE"
    LIMIT_EXCEEDED = "LIMIT_EXCEEDED"
    IMAGE_ARCHIVED = "IMAGE_ARCHIVED"

    __str__ = str.__str__


StatusImageScanStatusOrStr: TypeAlias = Annotated[
    StatusImageScanStatus | str, open_enum_validator(StatusImageScanStatus)
]
