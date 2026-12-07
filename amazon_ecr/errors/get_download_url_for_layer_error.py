from __future__ import annotations

from dataclasses import dataclass
from typing import Final, TypeAlias

from ..core import ErrorMapper, RawError

GetDownloadUrlForLayerErrorBody: TypeAlias = RawError


@dataclass(frozen=True, slots=True)
class _GetDownloadUrlForLayerError:
    def map(self, status_code: int, content: bytes) -> GetDownloadUrlForLayerErrorBody:
        match status_code:
            case 400 | 500:
                return RawError(status_code, content)
            case _:
                return RawError(status_code, content)


get_download_url_for_layer_error_mapper: Final[
    ErrorMapper[GetDownloadUrlForLayerErrorBody]
] = _GetDownloadUrlForLayerError()
