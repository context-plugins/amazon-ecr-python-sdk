from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, RFC3339DateTime, SdkBaseModel
from .enums.status_stop_replication_backfill_response import StatusStopReplicationBackfillResponseOrStr
from .replication_destination import ReplicationDestination, ReplicationDestinationDict


class StopReplicationBackfillResponse(SdkBaseModel):
    registry_id: Optional[str] = Field(default=UNSET, alias="registryId")
    """The registry ID associated with the request."""

    replication_backfill_id: Optional[str] = Field(default=UNSET, alias="replicationBackfillId")
    """The ID of the replication backfill."""

    destination: Optional[ReplicationDestination] = UNSET
    status: Optional[StatusStopReplicationBackfillResponseOrStr] = UNSET
    """The current status of the replication backfill. When you stop a replication backfill, its status is STOPPED if
    the backfill is stopped immediately, or STOPPING if there are replications still in progress that must complete
    before the backfill stops."""

    started_at: Optional[RFC3339DateTime] = Field(default=UNSET, alias="startedAt")
    """The date and time, in JavaScript date format, when the replication backfill was started."""


class StopReplicationBackfillResponseDict(TypedDict):
    registry_id: NotRequired[str]
    replication_backfill_id: NotRequired[str]
    destination: NotRequired[ReplicationDestinationDict]
    status: NotRequired[StatusStopReplicationBackfillResponseOrStr]
    started_at: NotRequired[RFC3339DateTime]
