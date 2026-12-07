from __future__ import annotations

from dataclasses import dataclass
from typing import Final, TypeAlias

from ..core import ErrorMapper, RawError

BatchDeleteImageErrorBody: TypeAlias = RawError


@dataclass(frozen=True, slots=True)
class _BatchDeleteImageError:
    def map(self, status_code: int, content: bytes) -> BatchDeleteImageErrorBody:
        match status_code:
            case 400 | 500:
                return RawError(status_code, content)
            case _:
                return RawError(status_code, content)


batch_delete_image_error_mapper: Final[ErrorMapper[BatchDeleteImageErrorBody]] = _BatchDeleteImageError()
