from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .enums.result_status_filter import ResultStatusFilterOrStr


class DescribeReplicationBackfillResultsRequest(SdkBaseModel):
    registry_id: Optional[str] = Field(default=UNSET, alias="registryId")
    """The Amazon Web Services account ID associated with the registry that contains the replication backfill to
    describe. If you do not specify a registry, the default registry is assumed."""

    replication_backfill_id: str = Field(alias="replicationBackfillId")
    """The ID of the replication backfill to describe."""

    result_status_filter: Optional[ResultStatusFilterOrStr] = Field(default=UNSET, alias="resultStatusFilter")
    """The status used to filter the returned results. Each result has a status of COMPLETE or FAILED. If you omit this
    parameter, results with both statuses are returned."""

    max_results: Optional[int] = Field(default=UNSET, alias="maxResults")
    """The maximum number of replication backfill results returned by DescribeReplicationBackfillResults in paginated
    output. When this parameter is used, DescribeReplicationBackfillResults only returns maxResults results in a single
    page along with a nextToken response element. The remaining results of the initial request can be seen by sending
    another DescribeReplicationBackfillResults request with the returned nextToken value. This value can be between 1
    and 1000. If this parameter is not used, then DescribeReplicationBackfillResults returns up to 100 results and a
    nextToken value, if applicable."""

    next_token: Optional[str] = Field(default=UNSET, alias="nextToken")
    """The nextToken value returned from a previous paginated DescribeReplicationBackfillResults request where
    maxResults was used and the results exceeded the value of that parameter. Pagination continues from the end of the
    previous results that returned the nextToken value. This value is null when there are no more results to return.
    This token should be treated as an opaque identifier that is only used to retrieve the next items in a list and not
    for other programmatic purposes."""


class DescribeReplicationBackfillResultsRequestDict(TypedDict):
    registry_id: NotRequired[str]
    replication_backfill_id: str
    result_status_filter: NotRequired[ResultStatusFilterOrStr]
    max_results: NotRequired[int]
    next_token: NotRequired[str]
