from __future__ import annotations

from dataclasses import dataclass
from typing import Final, TypeAlias

from ..core import ErrorMapper, RawError

PutRegistryScanningConfigurationErrorBody: TypeAlias = RawError


@dataclass(frozen=True, slots=True)
class _PutRegistryScanningConfigurationError:
    def map(self, status_code: int, content: bytes) -> PutRegistryScanningConfigurationErrorBody:
        match status_code:
            case 400 | 500:
                return RawError(status_code, content)
            case _:
                return RawError(status_code, content)


put_registry_scanning_configuration_error_mapper: Final[
    ErrorMapper[PutRegistryScanningConfigurationErrorBody]
] = _PutRegistryScanningConfigurationError()
