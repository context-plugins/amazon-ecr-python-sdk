from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class XAmzTargetGetRegistryScanningConfiguration(str, Enum):
    AMAZON_EC2_CONTAINER_REGISTRY_V20150921_GET_REGISTRY_SCANNING_CONFIGURATION = "AmazonEC2ContainerRegistry_V20150921.GetRegistryScanningConfiguration"

    __str__ = str.__str__


XAmzTargetGetRegistryScanningConfigurationOrStr: TypeAlias = Annotated[
    XAmzTargetGetRegistryScanningConfiguration | str, open_enum_validator(XAmzTargetGetRegistryScanningConfiguration)
]
