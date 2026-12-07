from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class XAmzTargetDescribePullThroughCacheRules(str, Enum):
    AMAZON_EC2_CONTAINER_REGISTRY_V20150921_DESCRIBE_PULL_THROUGH_CACHE_RULES = "AmazonEC2ContainerRegistry_V20150921.DescribePullThroughCacheRules"

    __str__ = str.__str__


XAmzTargetDescribePullThroughCacheRulesOrStr: TypeAlias = Annotated[
    XAmzTargetDescribePullThroughCacheRules | str, open_enum_validator(XAmzTargetDescribePullThroughCacheRules)
]
