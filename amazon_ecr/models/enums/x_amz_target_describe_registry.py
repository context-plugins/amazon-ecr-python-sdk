from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class XAmzTargetDescribeRegistry(str, Enum):
    AMAZON_EC2_CONTAINER_REGISTRY_V20150921_DESCRIBE_REGISTRY = "AmazonEC2ContainerRegistry_V20150921.DescribeRegistry"

    __str__ = str.__str__


XAmzTargetDescribeRegistryOrStr: TypeAlias = Annotated[
    XAmzTargetDescribeRegistry | str, open_enum_validator(XAmzTargetDescribeRegistry)
]
