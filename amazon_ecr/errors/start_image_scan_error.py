from __future__ import annotations

from dataclasses import dataclass
from typing import Final, TypeAlias

from ..core import ErrorMapper, RawError

StartImageScanErrorBody: TypeAlias = RawError


@dataclass(frozen=True, slots=True)
class _StartImageScanError:
    def map(self, status_code: int, content: bytes) -> StartImageScanErrorBody:
        match status_code:
            case 400 | 500:
                return RawError(status_code, content)
            case _:
                return RawError(status_code, content)


start_image_scan_error_mapper: Final[ErrorMapper[StartImageScanErrorBody]] = _StartImageScanError()
