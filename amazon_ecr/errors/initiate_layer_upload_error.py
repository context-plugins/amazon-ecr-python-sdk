from __future__ import annotations

from dataclasses import dataclass
from typing import Final, TypeAlias

from ..core import ErrorMapper, RawError

InitiateLayerUploadErrorBody: TypeAlias = RawError


@dataclass(frozen=True, slots=True)
class _InitiateLayerUploadError:
    def map(self, status_code: int, content: bytes) -> InitiateLayerUploadErrorBody:
        match status_code:
            case 400 | 500:
                return RawError(status_code, content)
            case _:
                return RawError(status_code, content)


initiate_layer_upload_error_mapper: Final[ErrorMapper[InitiateLayerUploadErrorBody]] = _InitiateLayerUploadError()
