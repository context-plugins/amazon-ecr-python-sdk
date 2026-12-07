from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class XAmzTargetPutImageScanningConfiguration(str, Enum):
    AMAZON_EC2_CONTAINER_REGISTRY_V20150921_PUT_IMAGE_SCANNING_CONFIGURATION = "AmazonEC2ContainerRegistry_V20150921.PutImageScanningConfiguration"

    __str__ = str.__str__


XAmzTargetPutImageScanningConfigurationOrStr: TypeAlias = Annotated[
    XAmzTargetPutImageScanningConfiguration | str, open_enum_validator(XAmzTargetPutImageScanningConfiguration)
]
