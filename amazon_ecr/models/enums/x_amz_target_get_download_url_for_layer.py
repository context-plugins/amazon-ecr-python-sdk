from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class XAmzTargetGetDownloadUrlForLayer(str, Enum):
    AMAZON_EC2_CONTAINER_REGISTRY_V20150921_GET_DOWNLOAD_URL_FOR_LAYER = "AmazonEC2ContainerRegistry_V20150921.GetDownloadUrlForLayer"

    __str__ = str.__str__


XAmzTargetGetDownloadUrlForLayerOrStr: TypeAlias = Annotated[
    XAmzTargetGetDownloadUrlForLayer | str, open_enum_validator(XAmzTargetGetDownloadUrlForLayer)
]
