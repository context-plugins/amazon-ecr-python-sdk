from __future__ import annotations

from dataclasses import dataclass
from typing import Final, TypeAlias

from ..core import ErrorMapper, RawError

GetRepositoryCatalogDataErrorBody: TypeAlias = RawError


@dataclass(frozen=True, slots=True)
class _GetRepositoryCatalogDataError:
    def map(self, status_code: int, content: bytes) -> GetRepositoryCatalogDataErrorBody:
        match status_code:
            case 400 | 500:
                return RawError(status_code, content)
            case _:
                return RawError(status_code, content)


get_repository_catalog_data_error_mapper: Final[
    ErrorMapper[GetRepositoryCatalogDataErrorBody]
] = _GetRepositoryCatalogDataError()
