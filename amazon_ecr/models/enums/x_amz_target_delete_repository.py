from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class XAmzTargetDeleteRepository(str, Enum):
    AMAZON_EC2_CONTAINER_REGISTRY_V20150921_DELETE_REPOSITORY = "AmazonEC2ContainerRegistry_V20150921.DeleteRepository"

    __str__ = str.__str__


XAmzTargetDeleteRepositoryOrStr: TypeAlias = Annotated[
    XAmzTargetDeleteRepository | str, open_enum_validator(XAmzTargetDeleteRepository)
]
