from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class XAmzTargetStartLifecyclePolicyPreview(str, Enum):
    AMAZON_EC2_CONTAINER_REGISTRY_V20150921_START_LIFECYCLE_POLICY_PREVIEW = "AmazonEC2ContainerRegistry_V20150921.StartLifecyclePolicyPreview"

    __str__ = str.__str__


XAmzTargetStartLifecyclePolicyPreviewOrStr: TypeAlias = Annotated[
    XAmzTargetStartLifecyclePolicyPreview | str, open_enum_validator(XAmzTargetStartLifecyclePolicyPreview)
]
