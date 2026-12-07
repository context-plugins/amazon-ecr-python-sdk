from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class XAmzTargetDescribeRepositories(str, Enum):
    AMAZON_EC2_CONTAINER_REGISTRY_V20150921_DESCRIBE_REPOSITORIES = "AmazonEC2ContainerRegistry_V20150921.DescribeRepositories"

    __str__ = str.__str__


XAmzTargetDescribeRepositoriesOrStr: TypeAlias = Annotated[
    XAmzTargetDescribeRepositories | str, open_enum_validator(XAmzTargetDescribeRepositories)
]
