from __future__ import annotations

from dataclasses import dataclass
from typing import Final, TypeAlias

from ..core import ErrorMapper, RawError

PutRegistryCatalogDataErrorBody: TypeAlias = RawError


@dataclass(frozen=True, slots=True)
class _PutRegistryCatalogDataError:
    def map(self, status_code: int, content: bytes) -> PutRegistryCatalogDataErrorBody:
        match status_code:
            case 400 | 500:
                return RawError(status_code, content)
            case _:
                return RawError(status_code, content)


put_registry_catalog_data_error_mapper: Final[
    ErrorMapper[PutRegistryCatalogDataErrorBody]
] = _PutRegistryCatalogDataError()
