from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, RFC3339DateTime, SdkBaseModel
from .enums.status_describe_replication_backfill_results_response import (
    StatusDescribeReplicationBackfillResultsResponseOrStr,
)
from .replication_backfill_progress import ReplicationBackfillProgress, ReplicationBackfillProgressDict
from .replication_backfill_result import ReplicationBackfillResult, ReplicationBackfillResultDict
from .replication_destination import ReplicationDestination, ReplicationDestinationDict


class DescribeReplicationBackfillResultsResponse(SdkBaseModel):
    registry_id: Optional[str] = Field(default=UNSET, alias="registryId")
    """The registry ID associated with the request."""

    replication_backfill_id: Optional[str] = Field(default=UNSET, alias="replicationBackfillId")
    """The ID of the replication backfill."""

    destination: Optional[ReplicationDestination] = UNSET
    status: Optional[StatusDescribeReplicationBackfillResultsResponseOrStr] = UNSET
    """The current status of the replication backfill."""

    failure_code: Optional[str] = Field(default=UNSET, alias="failureCode")
    """The failure code for a replication backfill that has failed."""

    progress: Optional[ReplicationBackfillProgress] = UNSET
    results: Optional[list[ReplicationBackfillResult]] = UNSET
    """The per-image results for the replication backfill. Results are available only after the replication backfill
    reaches a terminal status."""

    started_at: Optional[RFC3339DateTime] = Field(default=UNSET, alias="startedAt")
    """The date and time, in JavaScript date format, when the replication backfill was started."""

    ended_at: Optional[RFC3339DateTime] = Field(default=UNSET, alias="endedAt")
    """The date and time, in JavaScript date format, when the replication backfill ended. This value is null while the
    replication backfill is still in progress."""

    next_token: Optional[str] = Field(default=UNSET, alias="nextToken")
    """The nextToken value to include in a future DescribeReplicationBackfillResults request. When the results of a
    DescribeReplicationBackfillResults request exceed maxResults, this value can be used to retrieve the next page of
    results. This value is null when there are no more results to return."""


class DescribeReplicationBackfillResultsResponseDict(TypedDict):
    registry_id: NotRequired[str]
    replication_backfill_id: NotRequired[str]
    destination: NotRequired[ReplicationDestinationDict]
    status: NotRequired[StatusDescribeReplicationBackfillResultsResponseOrStr]
    failure_code: NotRequired[str]
    progress: NotRequired[ReplicationBackfillProgressDict]
    results: NotRequired[list[ReplicationBackfillResultDict]]
    started_at: NotRequired[RFC3339DateTime]
    ended_at: NotRequired[RFC3339DateTime]
    next_token: NotRequired[str]
