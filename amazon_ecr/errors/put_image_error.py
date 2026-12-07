from __future__ import annotations

from dataclasses import dataclass
from typing import Final, TypeAlias

from ..core import ErrorMapper, RawError

PutImageErrorBody: TypeAlias = RawError


@dataclass(frozen=True, slots=True)
class _PutImageError:
    def map(self, status_code: int, content: bytes) -> PutImageErrorBody:
        match status_code:
            case 400 | 500:
                return RawError(status_code, content)
            case _:
                return RawError(status_code, content)


put_image_error_mapper: Final[ErrorMapper[PutImageErrorBody]] = _PutImageError()
