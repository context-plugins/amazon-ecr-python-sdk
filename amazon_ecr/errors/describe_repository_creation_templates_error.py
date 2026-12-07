from __future__ import annotations

from dataclasses import dataclass
from typing import Final, TypeAlias

from ..core import ErrorMapper, RawError

DescribeRepositoryCreationTemplatesErrorBody: TypeAlias = RawError


@dataclass(frozen=True, slots=True)
class _DescribeRepositoryCreationTemplatesError:
    def map(self, status_code: int, content: bytes) -> DescribeRepositoryCreationTemplatesErrorBody:
        match status_code:
            case 400 | 500:
                return RawError(status_code, content)
            case _:
                return RawError(status_code, content)


describe_repository_creation_templates_error_mapper: Final[
    ErrorMapper[DescribeRepositoryCreationTemplatesErrorBody]
] = _DescribeRepositoryCreationTemplatesError()
