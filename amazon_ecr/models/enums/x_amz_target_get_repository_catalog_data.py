from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class XAmzTargetGetRepositoryCatalogData(str, Enum):
    SPENCER_FRONTEND_SERVICE_GET_REPOSITORY_CATALOG_DATA = "SpencerFrontendService.GetRepositoryCatalogData"

    __str__ = str.__str__


XAmzTargetGetRepositoryCatalogDataOrStr: TypeAlias = Annotated[
    XAmzTargetGetRepositoryCatalogData | str, open_enum_validator(XAmzTargetGetRepositoryCatalogData)
]
