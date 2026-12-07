from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class XAmzTargetInitiateLayerUpload(str, Enum):
    AMAZON_EC2_CONTAINER_REGISTRY_V20150921_INITIATE_LAYER_UPLOAD = "AmazonEC2ContainerRegistry_V20150921.InitiateLayerUpload"

    __str__ = str.__str__


XAmzTargetInitiateLayerUploadOrStr: TypeAlias = Annotated[
    XAmzTargetInitiateLayerUpload | str, open_enum_validator(XAmzTargetInitiateLayerUpload)
]
