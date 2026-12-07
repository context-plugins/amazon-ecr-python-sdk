from __future__ import annotations

from dataclasses import dataclass
from typing import Final, TypeAlias

from ..core import ErrorMapper, RawError

CompleteLayerUploadErrorBody: TypeAlias = RawError


@dataclass(frozen=True, slots=True)
class _CompleteLayerUploadError:
    def map(self, status_code: int, content: bytes) -> CompleteLayerUploadErrorBody:
        match status_code:
            case 400 | 500:
                return RawError(status_code, content)
            case _:
                return RawError(status_code, content)


complete_layer_upload_error_mapper: Final[ErrorMapper[CompleteLayerUploadErrorBody]] = _CompleteLayerUploadError()
