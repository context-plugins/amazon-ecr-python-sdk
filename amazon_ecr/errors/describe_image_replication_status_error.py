from __future__ import annotations

from dataclasses import dataclass
from typing import Final, TypeAlias

from ..core import ErrorMapper, RawError

DescribeImageReplicationStatusErrorBody: TypeAlias = RawError


@dataclass(frozen=True, slots=True)
class _DescribeImageReplicationStatusError:
    def map(self, status_code: int, content: bytes) -> DescribeImageReplicationStatusErrorBody:
        match status_code:
            case 400 | 500:
                return RawError(status_code, content)
            case _:
                return RawError(status_code, content)


describe_image_replication_status_error_mapper: Final[
    ErrorMapper[DescribeImageReplicationStatusErrorBody]
] = _DescribeImageReplicationStatusError()
