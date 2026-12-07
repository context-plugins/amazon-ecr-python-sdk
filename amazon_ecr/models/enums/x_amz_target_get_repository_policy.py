from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class XAmzTargetGetRepositoryPolicy(str, Enum):
    AMAZON_EC2_CONTAINER_REGISTRY_V20150921_GET_REPOSITORY_POLICY = "AmazonEC2ContainerRegistry_V20150921.GetRepositoryPolicy"

    __str__ = str.__str__


XAmzTargetGetRepositoryPolicyOrStr: TypeAlias = Annotated[
    XAmzTargetGetRepositoryPolicy | str, open_enum_validator(XAmzTargetGetRepositoryPolicy)
]
