from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class XAmzTargetListImageReferrers(str, Enum):
    AMAZON_EC2_CONTAINER_REGISTRY_V20150921_LIST_IMAGE_REFERRERS = "AmazonEC2ContainerRegistry_V20150921.ListImageReferrers"

    __str__ = str.__str__


XAmzTargetListImageReferrersOrStr: TypeAlias = Annotated[
    XAmzTargetListImageReferrers | str, open_enum_validator(XAmzTargetListImageReferrers)
]
