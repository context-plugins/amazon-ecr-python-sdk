from __future__ import annotations

from dataclasses import dataclass
from typing import Final, TypeAlias

from ..core import ErrorMapper, RawError

DeleteSigningConfigurationErrorBody: TypeAlias = RawError


@dataclass(frozen=True, slots=True)
class _DeleteSigningConfigurationError:
    def map(self, status_code: int, content: bytes) -> DeleteSigningConfigurationErrorBody:
        match status_code:
            case 400 | 500:
                return RawError(status_code, content)
            case _:
                return RawError(status_code, content)


delete_signing_configuration_error_mapper: Final[
    ErrorMapper[DeleteSigningConfigurationErrorBody]
] = _DeleteSigningConfigurationError()
