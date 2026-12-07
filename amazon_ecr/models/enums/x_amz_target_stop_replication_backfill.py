from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class XAmzTargetStopReplicationBackfill(str, Enum):
    AMAZON_EC2_CONTAINER_REGISTRY_V20150921_STOP_REPLICATION_BACKFILL = "AmazonEC2ContainerRegistry_V20150921.StopReplicationBackfill"

    __str__ = str.__str__


XAmzTargetStopReplicationBackfillOrStr: TypeAlias = Annotated[
    XAmzTargetStopReplicationBackfill | str, open_enum_validator(XAmzTargetStopReplicationBackfill)
]
