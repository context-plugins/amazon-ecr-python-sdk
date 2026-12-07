from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class XAmzTargetListTagsForResource(str, Enum):
    AMAZON_EC2_CONTAINER_REGISTRY_V20150921_LIST_TAGS_FOR_RESOURCE = "AmazonEC2ContainerRegistry_V20150921.ListTagsForResource"

    __str__ = str.__str__


XAmzTargetListTagsForResourceOrStr: TypeAlias = Annotated[
    XAmzTargetListTagsForResource | str, open_enum_validator(XAmzTargetListTagsForResource)
]
