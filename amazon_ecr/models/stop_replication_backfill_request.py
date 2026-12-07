from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel


class StopReplicationBackfillRequest(SdkBaseModel):
    registry_id: Optional[str] = Field(default=UNSET, alias="registryId")
    """The Amazon Web Services account ID associated with the registry that contains the replication backfill to stop.
    If you do not specify a registry, the default registry is assumed."""

    replication_backfill_id: str = Field(alias="replicationBackfillId")
    """The ID of the replication backfill to stop."""


class StopReplicationBackfillRequestDict(TypedDict):
    registry_id: NotRequired[str]
    replication_backfill_id: str
