from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class XAmzTargetGetLifecyclePolicyPreview(str, Enum):
    AMAZON_EC2_CONTAINER_REGISTRY_V20150921_GET_LIFECYCLE_POLICY_PREVIEW = "AmazonEC2ContainerRegistry_V20150921.GetLifecyclePolicyPreview"

    __str__ = str.__str__


XAmzTargetGetLifecyclePolicyPreviewOrStr: TypeAlias = Annotated[
    XAmzTargetGetLifecyclePolicyPreview | str, open_enum_validator(XAmzTargetGetLifecyclePolicyPreview)
]
