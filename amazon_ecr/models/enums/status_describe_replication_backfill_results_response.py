from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class StatusDescribeReplicationBackfillResultsResponse(str, Enum):
    """The current status of the replication backfill."""

    PREPARING = "PREPARING"
    IN_PROGRESS = "IN_PROGRESS"
    COMPLETE = "COMPLETE"
    FAILED = "FAILED"
    STOPPING = "STOPPING"
    STOPPED = "STOPPED"

    __str__ = str.__str__


StatusDescribeReplicationBackfillResultsResponseOrStr: TypeAlias = Annotated[
    StatusDescribeReplicationBackfillResultsResponse | str,
    open_enum_validator(StatusDescribeReplicationBackfillResultsResponse),
]
