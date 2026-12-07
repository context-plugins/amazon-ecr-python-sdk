from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class XAmzTargetPutRegistryPolicy(str, Enum):
    AMAZON_EC2_CONTAINER_REGISTRY_V20150921_PUT_REGISTRY_POLICY = "AmazonEC2ContainerRegistry_V20150921.PutRegistryPolicy"

    __str__ = str.__str__


XAmzTargetPutRegistryPolicyOrStr: TypeAlias = Annotated[
    XAmzTargetPutRegistryPolicy | str, open_enum_validator(XAmzTargetPutRegistryPolicy)
]
