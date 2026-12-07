from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class XAmzTargetRegisterPullTimeUpdateExclusion(str, Enum):
    AMAZON_EC2_CONTAINER_REGISTRY_V20150921_REGISTER_PULL_TIME_UPDATE_EXCLUSION = "AmazonEC2ContainerRegistry_V20150921.RegisterPullTimeUpdateExclusion"

    __str__ = str.__str__


XAmzTargetRegisterPullTimeUpdateExclusionOrStr: TypeAlias = Annotated[
    XAmzTargetRegisterPullTimeUpdateExclusion | str, open_enum_validator(XAmzTargetRegisterPullTimeUpdateExclusion)
]
