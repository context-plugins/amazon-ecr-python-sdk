from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class XAmzTargetPutRepositoryCatalogData(str, Enum):
    SPENCER_FRONTEND_SERVICE_PUT_REPOSITORY_CATALOG_DATA = "SpencerFrontendService.PutRepositoryCatalogData"

    __str__ = str.__str__


XAmzTargetPutRepositoryCatalogDataOrStr: TypeAlias = Annotated[
    XAmzTargetPutRepositoryCatalogData | str, open_enum_validator(XAmzTargetPutRepositoryCatalogData)
]
