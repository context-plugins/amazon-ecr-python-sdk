from __future__ import annotations

from dataclasses import dataclass
from typing import Final, TypeAlias

from ..core import ErrorMapper, RawError

ListPullTimeUpdateExclusionsErrorBody: TypeAlias = RawError


@dataclass(frozen=True, slots=True)
class _ListPullTimeUpdateExclusionsError:
    def map(self, status_code: int, content: bytes) -> ListPullTimeUpdateExclusionsErrorBody:
        match status_code:
            case 400 | 500:
                return RawError(status_code, content)
            case _:
                return RawError(status_code, content)


list_pull_time_update_exclusions_error_mapper: Final[
    ErrorMapper[ListPullTimeUpdateExclusionsErrorBody]
] = _ListPullTimeUpdateExclusionsError()
