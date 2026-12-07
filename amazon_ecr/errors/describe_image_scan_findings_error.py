from __future__ import annotations

from dataclasses import dataclass
from typing import Final, TypeAlias

from ..core import ErrorMapper, RawError

DescribeImageScanFindingsErrorBody: TypeAlias = RawError


@dataclass(frozen=True, slots=True)
class _DescribeImageScanFindingsError:
    def map(self, status_code: int, content: bytes) -> DescribeImageScanFindingsErrorBody:
        match status_code:
            case 400 | 500:
                return RawError(status_code, content)
            case _:
                return RawError(status_code, content)


describe_image_scan_findings_error_mapper: Final[
    ErrorMapper[DescribeImageScanFindingsErrorBody]
] = _DescribeImageScanFindingsError()
