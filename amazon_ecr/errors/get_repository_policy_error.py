from __future__ import annotations

from dataclasses import dataclass
from typing import Final, TypeAlias

from ..core import ErrorMapper, RawError

GetRepositoryPolicyErrorBody: TypeAlias = RawError


@dataclass(frozen=True, slots=True)
class _GetRepositoryPolicyError:
    def map(self, status_code: int, content: bytes) -> GetRepositoryPolicyErrorBody:
        match status_code:
            case 400 | 500:
                return RawError(status_code, content)
            case _:
                return RawError(status_code, content)


get_repository_policy_error_mapper: Final[ErrorMapper[GetRepositoryPolicyErrorBody]] = _GetRepositoryPolicyError()
