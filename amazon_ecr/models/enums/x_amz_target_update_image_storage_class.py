from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class XAmzTargetUpdateImageStorageClass(str, Enum):
    AMAZON_EC2_CONTAINER_REGISTRY_V20150921_UPDATE_IMAGE_STORAGE_CLASS = "AmazonEC2ContainerRegistry_V20150921.UpdateImageStorageClass"

    __str__ = str.__str__


XAmzTargetUpdateImageStorageClassOrStr: TypeAlias = Annotated[
    XAmzTargetUpdateImageStorageClass | str, open_enum_validator(XAmzTargetUpdateImageStorageClass)
]
