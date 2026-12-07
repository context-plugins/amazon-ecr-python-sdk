from __future__ import annotations

from dataclasses import dataclass
from typing import Final, TypeAlias

from ..core import ErrorMapper, RawError

PutRepositoryCatalogDataErrorBody: TypeAlias = RawError


@dataclass(frozen=True, slots=True)
class _PutRepositoryCatalogDataError:
    def map(self, status_code: int, content: bytes) -> PutRepositoryCatalogDataErrorBody:
        match status_code:
            case 400 | 500:
                return RawError(status_code, content)
            case _:
                return RawError(status_code, content)


put_repository_catalog_data_error_mapper: Final[
    ErrorMapper[PutRepositoryCatalogDataErrorBody]
] = _PutRepositoryCatalogDataError()
