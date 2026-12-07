from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class XAmzTargetAmazonElasticContainerRegistryRegistryPolicyApi(str, Enum):
    AMAZON_EC2_CONTAINER_REGISTRY_V20150921_DELETE_REGISTRY_POLICY = "AmazonEC2ContainerRegistry_V20150921.DeleteRegistryPolicy"

    __str__ = str.__str__


XAmzTargetAmazonElasticContainerRegistryRegistryPolicyApiOrStr: TypeAlias = Annotated[
    XAmzTargetAmazonElasticContainerRegistryRegistryPolicyApi | str,
    open_enum_validator(XAmzTargetAmazonElasticContainerRegistryRegistryPolicyApi),
]
