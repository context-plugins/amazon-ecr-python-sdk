from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class XAmzTargetCreateRepository(str, Enum):
    AMAZON_EC2_CONTAINER_REGISTRY_V20150921_CREATE_REPOSITORY = "AmazonEC2ContainerRegistry_V20150921.CreateRepository"

    __str__ = str.__str__


XAmzTargetCreateRepositoryOrStr: TypeAlias = Annotated[
    XAmzTargetCreateRepository | str, open_enum_validator(XAmzTargetCreateRepository)
]
