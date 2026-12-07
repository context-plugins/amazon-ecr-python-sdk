from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class XAmzTargetGetRegistryCatalogData(str, Enum):
    SPENCER_FRONTEND_SERVICE_GET_REGISTRY_CATALOG_DATA = "SpencerFrontendService.GetRegistryCatalogData"

    __str__ = str.__str__


XAmzTargetGetRegistryCatalogDataOrStr: TypeAlias = Annotated[
    XAmzTargetGetRegistryCatalogData | str, open_enum_validator(XAmzTargetGetRegistryCatalogData)
]
