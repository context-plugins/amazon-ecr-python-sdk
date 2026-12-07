from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class XAmzTargetValidatePullThroughCacheRule(str, Enum):
    AMAZON_EC2_CONTAINER_REGISTRY_V20150921_VALIDATE_PULL_THROUGH_CACHE_RULE = "AmazonEC2ContainerRegistry_V20150921.ValidatePullThroughCacheRule"

    __str__ = str.__str__


XAmzTargetValidatePullThroughCacheRuleOrStr: TypeAlias = Annotated[
    XAmzTargetValidatePullThroughCacheRule | str, open_enum_validator(XAmzTargetValidatePullThroughCacheRule)
]
