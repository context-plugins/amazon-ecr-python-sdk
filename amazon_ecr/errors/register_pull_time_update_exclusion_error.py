from __future__ import annotations

from dataclasses import dataclass
from typing import Final, TypeAlias

from ..core import ErrorMapper, RawError

RegisterPullTimeUpdateExclusionErrorBody: TypeAlias = RawError


@dataclass(frozen=True, slots=True)
class _RegisterPullTimeUpdateExclusionError:
    def map(self, status_code: int, content: bytes) -> RegisterPullTimeUpdateExclusionErrorBody:
        match status_code:
            case 400 | 500:
                return RawError(status_code, content)
            case _:
                return RawError(status_code, content)


register_pull_time_update_exclusion_error_mapper: Final[
    ErrorMapper[RegisterPullTimeUpdateExclusionErrorBody]
] = _RegisterPullTimeUpdateExclusionError()
