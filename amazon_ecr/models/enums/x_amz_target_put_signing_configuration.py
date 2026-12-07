from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class XAmzTargetPutSigningConfiguration(str, Enum):
    AMAZON_EC2_CONTAINER_REGISTRY_V20150921_PUT_SIGNING_CONFIGURATION = "AmazonEC2ContainerRegistry_V20150921.PutSigningConfiguration"

    __str__ = str.__str__


XAmzTargetPutSigningConfigurationOrStr: TypeAlias = Annotated[
    XAmzTargetPutSigningConfiguration | str, open_enum_validator(XAmzTargetPutSigningConfiguration)
]
