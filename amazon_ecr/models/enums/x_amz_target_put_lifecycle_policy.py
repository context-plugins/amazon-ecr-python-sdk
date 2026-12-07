from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class XAmzTargetPutLifecyclePolicy(str, Enum):
    AMAZON_EC2_CONTAINER_REGISTRY_V20150921_PUT_LIFECYCLE_POLICY = "AmazonEC2ContainerRegistry_V20150921.PutLifecyclePolicy"

    __str__ = str.__str__


XAmzTargetPutLifecyclePolicyOrStr: TypeAlias = Annotated[
    XAmzTargetPutLifecyclePolicy | str, open_enum_validator(XAmzTargetPutLifecyclePolicy)
]
