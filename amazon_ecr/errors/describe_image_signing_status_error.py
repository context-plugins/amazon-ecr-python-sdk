from __future__ import annotations

from dataclasses import dataclass
from typing import Final, TypeAlias

from ..core import ErrorMapper, RawError

DescribeImageSigningStatusErrorBody: TypeAlias = RawError


@dataclass(frozen=True, slots=True)
class _DescribeImageSigningStatusError:
    def map(self, status_code: int, content: bytes) -> DescribeImageSigningStatusErrorBody:
        match status_code:
            case 400 | 500:
                return RawError(status_code, content)
            case _:
                return RawError(status_code, content)


describe_image_signing_status_error_mapper: Final[
    ErrorMapper[DescribeImageSigningStatusErrorBody]
] = _DescribeImageSigningStatusError()
