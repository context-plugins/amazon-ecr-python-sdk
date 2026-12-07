from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class XAmzTargetAmazonElasticContainerRegistryReplicationBackfillApi(str, Enum):
    AMAZON_EC2_CONTAINER_REGISTRY_V20150921_LIST_REPLICATION_BACKFILLS = "AmazonEC2ContainerRegistry_V20150921.ListReplicationBackfills"

    __str__ = str.__str__


XAmzTargetAmazonElasticContainerRegistryReplicationBackfillApiOrStr: TypeAlias = Annotated[
    XAmzTargetAmazonElasticContainerRegistryReplicationBackfillApi | str,
    open_enum_validator(XAmzTargetAmazonElasticContainerRegistryReplicationBackfillApi),
]
