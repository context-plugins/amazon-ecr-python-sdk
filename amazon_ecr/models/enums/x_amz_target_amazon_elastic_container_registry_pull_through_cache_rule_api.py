from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class XAmzTargetAmazonElasticContainerRegistryPullThroughCacheRuleApi(str, Enum):
    AMAZON_EC2_CONTAINER_REGISTRY_V20150921_CREATE_PULL_THROUGH_CACHE_RULE = "AmazonEC2ContainerRegistry_V20150921.CreatePullThroughCacheRule"

    __str__ = str.__str__


XAmzTargetAmazonElasticContainerRegistryPullThroughCacheRuleApiOrStr: TypeAlias = Annotated[
    XAmzTargetAmazonElasticContainerRegistryPullThroughCacheRuleApi | str,
    open_enum_validator(XAmzTargetAmazonElasticContainerRegistryPullThroughCacheRuleApi),
]
