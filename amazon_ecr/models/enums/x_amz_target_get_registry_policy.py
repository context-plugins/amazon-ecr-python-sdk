from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class XAmzTargetGetRegistryPolicy(str, Enum):
    AMAZON_EC2_CONTAINER_REGISTRY_V20150921_GET_REGISTRY_POLICY = "AmazonEC2ContainerRegistry_V20150921.GetRegistryPolicy"

    __str__ = str.__str__


XAmzTargetGetRegistryPolicyOrStr: TypeAlias = Annotated[
    XAmzTargetGetRegistryPolicy | str, open_enum_validator(XAmzTargetGetRegistryPolicy)
]
