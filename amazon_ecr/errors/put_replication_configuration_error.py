from __future__ import annotations

from dataclasses import dataclass
from typing import Final, TypeAlias

from ..core import ErrorMapper, RawError

PutReplicationConfigurationErrorBody: TypeAlias = RawError


@dataclass(frozen=True, slots=True)
class _PutReplicationConfigurationError:
    def map(self, status_code: int, content: bytes) -> PutReplicationConfigurationErrorBody:
        match status_code:
            case 400 | 500:
                return RawError(status_code, content)
            case _:
                return RawError(status_code, content)


put_replication_configuration_error_mapper: Final[
    ErrorMapper[PutReplicationConfigurationErrorBody]
] = _PutReplicationConfigurationError()
