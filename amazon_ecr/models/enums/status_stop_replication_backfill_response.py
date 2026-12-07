from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class StatusStopReplicationBackfillResponse(str, Enum):
    """The current status of the replication backfill. When you stop a replication backfill, its status is STOPPED if
    the backfill is stopped immediately, or STOPPING if there are replications still in progress that must complete
    before the backfill stops."""

    PREPARING = "PREPARING"
    IN_PROGRESS = "IN_PROGRESS"
    COMPLETE = "COMPLETE"
    FAILED = "FAILED"
    STOPPING = "STOPPING"
    STOPPED = "STOPPED"

    __str__ = str.__str__


StatusStopReplicationBackfillResponseOrStr: TypeAlias = Annotated[
    StatusStopReplicationBackfillResponse | str, open_enum_validator(StatusStopReplicationBackfillResponse)
]
