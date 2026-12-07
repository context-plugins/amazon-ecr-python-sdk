from __future__ import annotations

from dataclasses import dataclass
from typing import Final, TypeAlias

from ..core import ErrorMapper, RawError

GetAuthorizationTokenErrorBody: TypeAlias = RawError


@dataclass(frozen=True, slots=True)
class _GetAuthorizationTokenError:
    def map(self, status_code: int, content: bytes) -> GetAuthorizationTokenErrorBody:
        match status_code:
            case 400 | 500:
                return RawError(status_code, content)
            case _:
                return RawError(status_code, content)


get_authorization_token_error_mapper: Final[ErrorMapper[GetAuthorizationTokenErrorBody]] = _GetAuthorizationTokenError()
