from __future__ import annotations

from dataclasses import dataclass
from typing import Final, TypeAlias

from ..core import ErrorMapper, RawError

ListImagesErrorBody: TypeAlias = RawError


@dataclass(frozen=True, slots=True)
class _ListImagesError:
    def map(self, status_code: int, content: bytes) -> ListImagesErrorBody:
        match status_code:
            case 400 | 500:
                return RawError(status_code, content)
            case _:
                return RawError(status_code, content)


list_images_error_mapper: Final[ErrorMapper[ListImagesErrorBody]] = _ListImagesError()
