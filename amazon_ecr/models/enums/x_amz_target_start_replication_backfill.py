from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class XAmzTargetStartReplicationBackfill(str, Enum):
    AMAZON_EC2_CONTAINER_REGISTRY_V20150921_START_REPLICATION_BACKFILL = "AmazonEC2ContainerRegistry_V20150921.StartReplicationBackfill"

    __str__ = str.__str__


XAmzTargetStartReplicationBackfillOrStr: TypeAlias = Annotated[
    XAmzTargetStartReplicationBackfill | str, open_enum_validator(XAmzTargetStartReplicationBackfill)
]
