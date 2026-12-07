from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class XAmzTargetBatchCheckLayerAvailability(str, Enum):
    AMAZON_EC2_CONTAINER_REGISTRY_V20150921_BATCH_CHECK_LAYER_AVAILABILITY = "AmazonEC2ContainerRegistry_V20150921.BatchCheckLayerAvailability"

    __str__ = str.__str__


XAmzTargetBatchCheckLayerAvailabilityOrStr: TypeAlias = Annotated[
    XAmzTargetBatchCheckLayerAvailability | str, open_enum_validator(XAmzTargetBatchCheckLayerAvailability)
]
