from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class StatusStartReplicationBackfillResponse(str, Enum):
    """The current status of the replication backfill. A newly started replication backfill is returned with a status of
    PREPARING."""

    PREPARING = "PREPARING"
    IN_PROGRESS = "IN_PROGRESS"
    COMPLETE = "COMPLETE"
    FAILED = "FAILED"
    STOPPING = "STOPPING"
    STOPPED = "STOPPED"

    __str__ = str.__str__


StatusStartReplicationBackfillResponseOrStr: TypeAlias = Annotated[
    StatusStartReplicationBackfillResponse | str, open_enum_validator(StatusStartReplicationBackfillResponse)
]
