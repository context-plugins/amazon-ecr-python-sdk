from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class XAmzTargetAmazonElasticContainerRegistryPullTimeUpdateExclusionApi(str, Enum):
    AMAZON_EC2_CONTAINER_REGISTRY_V20150921_DEREGISTER_PULL_TIME_UPDATE_EXCLUSION = "AmazonEC2ContainerRegistry_V20150921.DeregisterPullTimeUpdateExclusion"

    __str__ = str.__str__


XAmzTargetAmazonElasticContainerRegistryPullTimeUpdateExclusionApiOrStr: TypeAlias = Annotated[
    XAmzTargetAmazonElasticContainerRegistryPullTimeUpdateExclusionApi | str,
    open_enum_validator(XAmzTargetAmazonElasticContainerRegistryPullTimeUpdateExclusionApi),
]
