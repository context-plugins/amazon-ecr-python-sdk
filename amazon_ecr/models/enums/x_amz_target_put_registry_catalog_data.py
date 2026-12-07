from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class XAmzTargetPutRegistryCatalogData(str, Enum):
    SPENCER_FRONTEND_SERVICE_PUT_REGISTRY_CATALOG_DATA = "SpencerFrontendService.PutRegistryCatalogData"

    __str__ = str.__str__


XAmzTargetPutRegistryCatalogDataOrStr: TypeAlias = Annotated[
    XAmzTargetPutRegistryCatalogData | str, open_enum_validator(XAmzTargetPutRegistryCatalogData)
]
