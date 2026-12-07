from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .replication_destination import ReplicationDestination, ReplicationDestinationDict


class StartReplicationBackfillRequest(SdkBaseModel):
    registry_id: Optional[str] = Field(default=UNSET, alias="registryId")
    """The Amazon Web Services account ID associated with the registry from which to start the replication backfill. If
    you do not specify a registry, the default registry is assumed."""

    destination: ReplicationDestination


class StartReplicationBackfillRequestDict(TypedDict):
    registry_id: NotRequired[str]
    destination: ReplicationDestinationDict
