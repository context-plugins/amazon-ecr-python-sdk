from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class XAmzTargetListImages(str, Enum):
    AMAZON_EC2_CONTAINER_REGISTRY_V20150921_LIST_IMAGES = "AmazonEC2ContainerRegistry_V20150921.ListImages"

    __str__ = str.__str__


XAmzTargetListImagesOrStr: TypeAlias = Annotated[XAmzTargetListImages | str, open_enum_validator(XAmzTargetListImages)]
