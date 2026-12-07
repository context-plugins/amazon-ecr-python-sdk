from __future__ import annotations

from dataclasses import dataclass
from typing import Final, TypeAlias

from ..core import ErrorMapper, RawError

GetAccountSettingErrorBody: TypeAlias = RawError


@dataclass(frozen=True, slots=True)
class _GetAccountSettingError:
    def map(self, status_code: int, content: bytes) -> GetAccountSettingErrorBody:
        match status_code:
            case 400 | 500:
                return RawError(status_code, content)
            case _:
                return RawError(status_code, content)


get_account_setting_error_mapper: Final[ErrorMapper[GetAccountSettingErrorBody]] = _GetAccountSettingError()
