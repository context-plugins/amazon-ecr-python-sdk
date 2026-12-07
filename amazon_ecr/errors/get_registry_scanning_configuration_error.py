from __future__ import annotations

from dataclasses import dataclass
from typing import Final, TypeAlias

from ..core import ErrorMapper, RawError

GetRegistryScanningConfigurationErrorBody: TypeAlias = RawError


@dataclass(frozen=True, slots=True)
class _GetRegistryScanningConfigurationError:
    def map(self, status_code: int, content: bytes) -> GetRegistryScanningConfigurationErrorBody:
        match status_code:
            case 400 | 500:
                return RawError(status_code, content)
            case _:
                return RawError(status_code, content)


get_registry_scanning_configuration_error_mapper: Final[
    ErrorMapper[GetRegistryScanningConfigurationErrorBody]
] = _GetRegistryScanningConfigurationError()
