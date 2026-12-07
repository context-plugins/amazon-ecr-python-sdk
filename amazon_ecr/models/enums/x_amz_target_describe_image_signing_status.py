from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class XAmzTargetDescribeImageSigningStatus(str, Enum):
    AMAZON_EC2_CONTAINER_REGISTRY_V20150921_DESCRIBE_IMAGE_SIGNING_STATUS = "AmazonEC2ContainerRegistry_V20150921.DescribeImageSigningStatus"

    __str__ = str.__str__


XAmzTargetDescribeImageSigningStatusOrStr: TypeAlias = Annotated[
    XAmzTargetDescribeImageSigningStatus | str, open_enum_validator(XAmzTargetDescribeImageSigningStatus)
]
