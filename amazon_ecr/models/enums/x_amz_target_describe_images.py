from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class XAmzTargetDescribeImages(str, Enum):
    AMAZON_EC2_CONTAINER_REGISTRY_V20150921_DESCRIBE_IMAGES = "AmazonEC2ContainerRegistry_V20150921.DescribeImages"

    __str__ = str.__str__


XAmzTargetDescribeImagesOrStr: TypeAlias = Annotated[
    XAmzTargetDescribeImages | str, open_enum_validator(XAmzTargetDescribeImages)
]
