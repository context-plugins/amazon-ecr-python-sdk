from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class XAmzTargetAmazonElasticContainerRegistryLifecyclePolicyApi(str, Enum):
    AMAZON_EC2_CONTAINER_REGISTRY_V20150921_DELETE_LIFECYCLE_POLICY = "AmazonEC2ContainerRegistry_V20150921.DeleteLifecyclePolicy"

    __str__ = str.__str__


XAmzTargetAmazonElasticContainerRegistryLifecyclePolicyApiOrStr: TypeAlias = Annotated[
    XAmzTargetAmazonElasticContainerRegistryLifecyclePolicyApi | str,
    open_enum_validator(XAmzTargetAmazonElasticContainerRegistryLifecyclePolicyApi),
]
