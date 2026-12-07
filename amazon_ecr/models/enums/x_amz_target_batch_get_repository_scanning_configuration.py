from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class XAmzTargetBatchGetRepositoryScanningConfiguration(str, Enum):
    AMAZON_EC2_CONTAINER_REGISTRY_V20150921_BATCH_GET_REPOSITORY_SCANNING_CONFIGURATION = "AmazonEC2ContainerRegistry_V20150921.BatchGetRepositoryScanningConfiguration"

    __str__ = str.__str__


XAmzTargetBatchGetRepositoryScanningConfigurationOrStr: TypeAlias = Annotated[
    XAmzTargetBatchGetRepositoryScanningConfiguration | str,
    open_enum_validator(XAmzTargetBatchGetRepositoryScanningConfiguration),
]
