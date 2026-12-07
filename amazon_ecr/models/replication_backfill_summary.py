from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, RFC3339DateTime, SdkBaseModel
from .enums.status_describe_replication_backfill_results_response import (
    StatusDescribeReplicationBackfillResultsResponseOrStr,
)
from .replication_backfill_progress import ReplicationBackfillProgress, ReplicationBackfillProgressDict
from .replication_destination import ReplicationDestination, ReplicationDestinationDict


class ReplicationBackfillSummary(SdkBaseModel):
    replication_backfill_id: str = Field(alias="replicationBackfillId")
    """The ID of the replication backfill."""

    destination: ReplicationDestination
    status: StatusDescribeReplicationBackfillResultsResponseOrStr
    """The current status of the replication backfill."""

    failure_code: Optional[str] = Field(default=UNSET, alias="failureCode")
    """The failure code for a replication backfill that has failed."""

    progress: Optional[ReplicationBackfillProgress] = UNSET
    started_at: RFC3339DateTime = Field(alias="startedAt")
    """The date and time, in JavaScript date format, when the replication backfill was started."""

    ended_at: Optional[RFC3339DateTime] = Field(default=UNSET, alias="endedAt")
    """The date and time, in JavaScript date format, when the replication backfill ended. This value is null while the
    replication backfill is still in progress."""


class ReplicationBackfillSummaryDict(TypedDict):
    replication_backfill_id: str
    destination: ReplicationDestinationDict
    status: StatusDescribeReplicationBackfillResultsResponseOrStr
    failure_code: NotRequired[str]
    progress: NotRequired[ReplicationBackfillProgressDict]
    started_at: RFC3339DateTime
    ended_at: NotRequired[RFC3339DateTime]
