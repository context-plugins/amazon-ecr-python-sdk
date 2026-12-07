from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class XAmzTargetBatchDeleteImage(str, Enum):
    AMAZON_EC2_CONTAINER_REGISTRY_V20150921_BATCH_DELETE_IMAGE = "AmazonEC2ContainerRegistry_V20150921.BatchDeleteImage"

    __str__ = str.__str__


XAmzTargetBatchDeleteImageOrStr: TypeAlias = Annotated[
    XAmzTargetBatchDeleteImage | str, open_enum_validator(XAmzTargetBatchDeleteImage)
]
