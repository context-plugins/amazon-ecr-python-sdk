from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class XAmzTargetListPullTimeUpdateExclusions(str, Enum):
    AMAZON_EC2_CONTAINER_REGISTRY_V20150921_LIST_PULL_TIME_UPDATE_EXCLUSIONS = "AmazonEC2ContainerRegistry_V20150921.ListPullTimeUpdateExclusions"

    __str__ = str.__str__


XAmzTargetListPullTimeUpdateExclusionsOrStr: TypeAlias = Annotated[
    XAmzTargetListPullTimeUpdateExclusions | str, open_enum_validator(XAmzTargetListPullTimeUpdateExclusions)
]
