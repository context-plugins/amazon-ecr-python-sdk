from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class XAmzTarget(str, Enum):
    AMAZON_EC2_CONTAINER_REGISTRY_V20150921_BATCH_GET_IMAGE = "AmazonEC2ContainerRegistry_V20150921.BatchGetImage"

    __str__ = str.__str__


XAmzTargetOrStr: TypeAlias = Annotated[XAmzTarget | str, open_enum_validator(XAmzTarget)]
