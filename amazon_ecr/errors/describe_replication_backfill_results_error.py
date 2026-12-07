from __future__ import annotations

from dataclasses import dataclass
from typing import Final, TypeAlias

from ..core import ErrorMapper, RawError

DescribeReplicationBackfillResultsErrorBody: TypeAlias = RawError


@dataclass(frozen=True, slots=True)
class _DescribeReplicationBackfillResultsError:
    def map(self, status_code: int, content: bytes) -> DescribeReplicationBackfillResultsErrorBody:
        match status_code:
            case 400 | 500:
                return RawError(status_code, content)
            case _:
                return RawError(status_code, content)


describe_replication_backfill_results_error_mapper: Final[
    ErrorMapper[DescribeReplicationBackfillResultsErrorBody]
] = _DescribeReplicationBackfillResultsError()
