from __future__ import annotations

from dataclasses import dataclass
from typing import Final, TypeAlias

from ..core import ErrorMapper, RawError

DeregisterPullTimeUpdateExclusionErrorBody: TypeAlias = RawError


@dataclass(frozen=True, slots=True)
class _DeregisterPullTimeUpdateExclusionError:
    def map(self, status_code: int, content: bytes) -> DeregisterPullTimeUpdateExclusionErrorBody:
        match status_code:
            case 400 | 500:
                return RawError(status_code, content)
            case _:
                return RawError(status_code, content)


deregister_pull_time_update_exclusion_error_mapper: Final[
    ErrorMapper[DeregisterPullTimeUpdateExclusionErrorBody]
] = _DeregisterPullTimeUpdateExclusionError()
