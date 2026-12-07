from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class XAmzTargetStartImageScan(str, Enum):
    AMAZON_EC2_CONTAINER_REGISTRY_V20150921_START_IMAGE_SCAN = "AmazonEC2ContainerRegistry_V20150921.StartImageScan"

    __str__ = str.__str__


XAmzTargetStartImageScanOrStr: TypeAlias = Annotated[
    XAmzTargetStartImageScan | str, open_enum_validator(XAmzTargetStartImageScan)
]
