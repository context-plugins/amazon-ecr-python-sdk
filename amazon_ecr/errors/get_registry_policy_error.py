from __future__ import annotations

from dataclasses import dataclass
from typing import Final, TypeAlias

from ..core import ErrorMapper, RawError

GetRegistryPolicyErrorBody: TypeAlias = RawError


@dataclass(frozen=True, slots=True)
class _GetRegistryPolicyError:
    def map(self, status_code: int, content: bytes) -> GetRegistryPolicyErrorBody:
        match status_code:
            case 400 | 500:
                return RawError(status_code, content)
            case _:
                return RawError(status_code, content)


get_registry_policy_error_mapper: Final[ErrorMapper[GetRegistryPolicyErrorBody]] = _GetRegistryPolicyError()
