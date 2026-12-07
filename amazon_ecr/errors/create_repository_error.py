from __future__ import annotations

from dataclasses import dataclass
from typing import Final, TypeAlias

from ..core import ErrorMapper, RawError

CreateRepositoryErrorBody: TypeAlias = RawError


@dataclass(frozen=True, slots=True)
class _CreateRepositoryError:
    def map(self, status_code: int, content: bytes) -> CreateRepositoryErrorBody:
        match status_code:
            case 400 | 500:
                return RawError(status_code, content)
            case _:
                return RawError(status_code, content)


create_repository_error_mapper: Final[ErrorMapper[CreateRepositoryErrorBody]] = _CreateRepositoryError()
