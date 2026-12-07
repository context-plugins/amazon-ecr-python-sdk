from __future__ import annotations

from dataclasses import dataclass
from typing import Final, TypeAlias

from ..core import ErrorMapper, RawError

DescribeImagesErrorBody: TypeAlias = RawError


@dataclass(frozen=True, slots=True)
class _DescribeImagesError:
    def map(self, status_code: int, content: bytes) -> DescribeImagesErrorBody:
        match status_code:
            case 400 | 500:
                return RawError(status_code, content)
            case _:
                return RawError(status_code, content)


describe_images_error_mapper: Final[ErrorMapper[DescribeImagesErrorBody]] = _DescribeImagesError()
