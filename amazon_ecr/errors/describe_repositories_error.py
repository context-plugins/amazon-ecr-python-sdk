from __future__ import annotations

from dataclasses import dataclass
from typing import Final, TypeAlias

from ..core import ErrorMapper, RawError

DescribeRepositoriesErrorBody: TypeAlias = RawError


@dataclass(frozen=True, slots=True)
class _DescribeRepositoriesError:
    def map(self, status_code: int, content: bytes) -> DescribeRepositoriesErrorBody:
        match status_code:
            case 400 | 500:
                return RawError(status_code, content)
            case _:
                return RawError(status_code, content)


describe_repositories_error_mapper: Final[ErrorMapper[DescribeRepositoriesErrorBody]] = _DescribeRepositoriesError()
