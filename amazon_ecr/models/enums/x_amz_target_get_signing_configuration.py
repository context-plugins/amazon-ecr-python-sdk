from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class XAmzTargetGetSigningConfiguration(str, Enum):
    AMAZON_EC2_CONTAINER_REGISTRY_V20150921_GET_SIGNING_CONFIGURATION = "AmazonEC2ContainerRegistry_V20150921.GetSigningConfiguration"

    __str__ = str.__str__


XAmzTargetGetSigningConfigurationOrStr: TypeAlias = Annotated[
    XAmzTargetGetSigningConfiguration | str, open_enum_validator(XAmzTargetGetSigningConfiguration)
]
