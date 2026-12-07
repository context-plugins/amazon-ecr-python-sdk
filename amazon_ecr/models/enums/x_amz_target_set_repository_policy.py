from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class XAmzTargetSetRepositoryPolicy(str, Enum):
    AMAZON_EC2_CONTAINER_REGISTRY_V20150921_SET_REPOSITORY_POLICY = "AmazonEC2ContainerRegistry_V20150921.SetRepositoryPolicy"

    __str__ = str.__str__


XAmzTargetSetRepositoryPolicyOrStr: TypeAlias = Annotated[
    XAmzTargetSetRepositoryPolicy | str, open_enum_validator(XAmzTargetSetRepositoryPolicy)
]
