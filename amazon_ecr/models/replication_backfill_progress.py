from __future__ import annotations

from pydantic import Field
from typing_extensions import TypedDict

from ..core import SdkBaseModel


class ReplicationBackfillProgress(SdkBaseModel):
    total_replication_count: int = Field(alias="totalReplicationCount")
    """The total number of replications that the backfill will perform. Each image and tag combination is counted as a
    single replication."""

    completed_replication_count: int = Field(alias="completedReplicationCount")
    """The number of replications that have completed successfully."""

    failed_replication_count: int = Field(alias="failedReplicationCount")
    """The number of replications that have failed."""

    failure_codes: list[str] = Field(alias="failureCodes")
    """The distinct failure codes for the replications that have failed. Each failure code appears at most once,
    regardless of how many replications failed with that code."""


class ReplicationBackfillProgressDict(TypedDict):
    total_replication_count: int
    completed_replication_count: int
    failed_replication_count: int
    failure_codes: list[str]
