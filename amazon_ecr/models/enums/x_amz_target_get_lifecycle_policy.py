from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class XAmzTargetGetLifecyclePolicy(str, Enum):
    AMAZON_EC2_CONTAINER_REGISTRY_V20150921_GET_LIFECYCLE_POLICY = "AmazonEC2ContainerRegistry_V20150921.GetLifecyclePolicy"

    __str__ = str.__str__


XAmzTargetGetLifecyclePolicyOrStr: TypeAlias = Annotated[
    XAmzTargetGetLifecyclePolicy | str, open_enum_validator(XAmzTargetGetLifecyclePolicy)
]
