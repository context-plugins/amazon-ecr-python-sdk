from __future__ import annotations

from dataclasses import dataclass
from typing import Final, TypeAlias

from ..core import ErrorMapper, RawError

PutLifecyclePolicyErrorBody: TypeAlias = RawError


@dataclass(frozen=True, slots=True)
class _PutLifecyclePolicyError:
    def map(self, status_code: int, content: bytes) -> PutLifecyclePolicyErrorBody:
        match status_code:
            case 400 | 500:
                return RawError(status_code, content)
            case _:
                return RawError(status_code, content)


put_lifecycle_policy_error_mapper: Final[ErrorMapper[PutLifecyclePolicyErrorBody]] = _PutLifecyclePolicyError()
