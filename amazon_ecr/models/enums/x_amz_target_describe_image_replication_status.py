from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class XAmzTargetDescribeImageReplicationStatus(str, Enum):
    AMAZON_EC2_CONTAINER_REGISTRY_V20150921_DESCRIBE_IMAGE_REPLICATION_STATUS = "AmazonEC2ContainerRegistry_V20150921.DescribeImageReplicationStatus"

    __str__ = str.__str__


XAmzTargetDescribeImageReplicationStatusOrStr: TypeAlias = Annotated[
    XAmzTargetDescribeImageReplicationStatus | str, open_enum_validator(XAmzTargetDescribeImageReplicationStatus)
]
