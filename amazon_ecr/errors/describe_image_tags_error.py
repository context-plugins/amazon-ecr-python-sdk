from __future__ import annotations

from dataclasses import dataclass
from typing import Final, TypeAlias

from ..core import ErrorMapper, RawError

DescribeImageTagsErrorBody: TypeAlias = RawError


@dataclass(frozen=True, slots=True)
class _DescribeImageTagsError:
    def map(self, status_code: int, content: bytes) -> DescribeImageTagsErrorBody:
        match status_code:
            case 400 | 500:
                return RawError(status_code, content)
            case _:
                return RawError(status_code, content)


describe_image_tags_error_mapper: Final[ErrorMapper[DescribeImageTagsErrorBody]] = _DescribeImageTagsError()
