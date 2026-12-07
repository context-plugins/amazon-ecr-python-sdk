from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class XAmzTargetUntagResource(str, Enum):
    AMAZON_EC2_CONTAINER_REGISTRY_V20150921_UNTAG_RESOURCE = "AmazonEC2ContainerRegistry_V20150921.UntagResource"

    __str__ = str.__str__


XAmzTargetUntagResourceOrStr: TypeAlias = Annotated[
    XAmzTargetUntagResource | str, open_enum_validator(XAmzTargetUntagResource)
]
