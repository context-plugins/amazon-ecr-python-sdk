from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .replication_backfill_summary import ReplicationBackfillSummary, ReplicationBackfillSummaryDict


class ListReplicationBackfillsResponse(SdkBaseModel):
    registry_id: Optional[str] = Field(default=UNSET, alias="registryId")
    """The registry ID associated with the request."""

    backfills: Optional[list[ReplicationBackfillSummary]] = UNSET
    """A list of the replication backfills for the registry."""

    next_token: Optional[str] = Field(default=UNSET, alias="nextToken")
    """The nextToken value to include in a future ListReplicationBackfills request. When the results of a
    ListReplicationBackfills request exceed maxResults, this value can be used to retrieve the next page of results.
    This value is null when there are no more results to return."""


class ListReplicationBackfillsResponseDict(TypedDict):
    registry_id: NotRequired[str]
    backfills: NotRequired[list[ReplicationBackfillSummaryDict]]
    next_token: NotRequired[str]
