from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class XAmzTargetPutImageTagMutability(str, Enum):
    AMAZON_EC2_CONTAINER_REGISTRY_V20150921_PUT_IMAGE_TAG_MUTABILITY = "AmazonEC2ContainerRegistry_V20150921.PutImageTagMutability"

    __str__ = str.__str__


XAmzTargetPutImageTagMutabilityOrStr: TypeAlias = Annotated[
    XAmzTargetPutImageTagMutability | str, open_enum_validator(XAmzTargetPutImageTagMutability)
]
