from __future__ import annotations

from dataclasses import dataclass
from typing import Final, TypeAlias

from ..core import ErrorMapper, RawError

StopReplicationBackfillErrorBody: TypeAlias = RawError


@dataclass(frozen=True, slots=True)
class _StopReplicationBackfillError:
    def map(self, status_code: int, content: bytes) -> StopReplicationBackfillErrorBody:
        match status_code:
            case 400 | 500:
                return RawError(status_code, content)
            case _:
                return RawError(status_code, content)


stop_replication_backfill_error_mapper: Final[
    ErrorMapper[StopReplicationBackfillErrorBody]
] = _StopReplicationBackfillError()
