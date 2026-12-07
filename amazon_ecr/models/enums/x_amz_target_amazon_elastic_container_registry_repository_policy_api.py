from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class XAmzTargetAmazonElasticContainerRegistryRepositoryPolicyApi(str, Enum):
    AMAZON_EC2_CONTAINER_REGISTRY_V20150921_DELETE_REPOSITORY_POLICY = "AmazonEC2ContainerRegistry_V20150921.DeleteRepositoryPolicy"

    __str__ = str.__str__


XAmzTargetAmazonElasticContainerRegistryRepositoryPolicyApiOrStr: TypeAlias = Annotated[
    XAmzTargetAmazonElasticContainerRegistryRepositoryPolicyApi | str,
    open_enum_validator(XAmzTargetAmazonElasticContainerRegistryRepositoryPolicyApi),
]
