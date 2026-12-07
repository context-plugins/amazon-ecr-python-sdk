from __future__ import annotations

from dataclasses import dataclass
from typing import Final, TypeAlias

from ..core import ErrorMapper, RawError

GetRegistryCatalogDataErrorBody: TypeAlias = RawError


@dataclass(frozen=True, slots=True)
class _GetRegistryCatalogDataError:
    def map(self, status_code: int, content: bytes) -> GetRegistryCatalogDataErrorBody:
        match status_code:
            case 400 | 500:
                return RawError(status_code, content)
            case _:
                return RawError(status_code, content)


get_registry_catalog_data_error_mapper: Final[
    ErrorMapper[GetRegistryCatalogDataErrorBody]
] = _GetRegistryCatalogDataError()
