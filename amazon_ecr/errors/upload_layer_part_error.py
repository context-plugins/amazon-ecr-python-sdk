from __future__ import annotations

from dataclasses import dataclass
from typing import Final, TypeAlias

from ..core import ErrorMapper, RawError

UploadLayerPartErrorBody: TypeAlias = RawError


@dataclass(frozen=True, slots=True)
class _UploadLayerPartError:
    def map(self, status_code: int, content: bytes) -> UploadLayerPartErrorBody:
        match status_code:
            case 400 | 500:
                return RawError(status_code, content)
            case _:
                return RawError(status_code, content)


upload_layer_part_error_mapper: Final[ErrorMapper[UploadLayerPartErrorBody]] = _UploadLayerPartError()
