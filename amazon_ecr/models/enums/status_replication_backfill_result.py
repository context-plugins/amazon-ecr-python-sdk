from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class StatusReplicationBackfillResult(str, Enum):
    """The replication status of the image."""

    COMPLETE = "COMPLETE"
    FAILED = "FAILED"

    __str__ = str.__str__


StatusReplicationBackfillResultOrStr: TypeAlias = Annotated[
    StatusReplicationBackfillResult | str, open_enum_validator(StatusReplicationBackfillResult)
]
