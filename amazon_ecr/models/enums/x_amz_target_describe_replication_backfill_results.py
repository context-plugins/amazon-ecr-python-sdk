from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class XAmzTargetDescribeReplicationBackfillResults(str, Enum):
    AMAZON_EC2_CONTAINER_REGISTRY_V20150921_DESCRIBE_REPLICATION_BACKFILL_RESULTS = "AmazonEC2ContainerRegistry_V20150921.DescribeReplicationBackfillResults"

    __str__ = str.__str__


XAmzTargetDescribeReplicationBackfillResultsOrStr: TypeAlias = Annotated[
    XAmzTargetDescribeReplicationBackfillResults | str,
    open_enum_validator(XAmzTargetDescribeReplicationBackfillResults),
]
