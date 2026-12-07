from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, RFC3339DateTime, SdkBaseModel
from .enums.status_start_replication_backfill_response import StatusStartReplicationBackfillResponseOrStr
from .replication_destination import ReplicationDestination, ReplicationDestinationDict


class StartReplicationBackfillResponse(SdkBaseModel):
    replication_backfill_id: Optional[str] = Field(default=UNSET, alias="replicationBackfillId")
    """The ID of the replication backfill that was started. Use this value to describe or stop the backfill."""

    registry_id: Optional[str] = Field(default=UNSET, alias="registryId")
    """The registry ID associated with the request."""

    destination: Optional[ReplicationDestination] = UNSET
    status: Optional[StatusStartReplicationBackfillResponseOrStr] = UNSET
    """The current status of the replication backfill. A newly started replication backfill is returned with a status of
    PREPARING."""

    started_at: Optional[RFC3339DateTime] = Field(default=UNSET, alias="startedAt")
    """The date and time, in JavaScript date format, when the replication backfill was started."""


class StartReplicationBackfillResponseDict(TypedDict):
    replication_backfill_id: NotRequired[str]
    registry_id: NotRequired[str]
    destination: NotRequired[ReplicationDestinationDict]
    status: NotRequired[StatusStartReplicationBackfillResponseOrStr]
    started_at: NotRequired[RFC3339DateTime]
