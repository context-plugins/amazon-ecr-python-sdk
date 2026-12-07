from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class XAmzTargetDescribeImageTags(str, Enum):
    SPENCER_FRONTEND_SERVICE_DESCRIBE_IMAGE_TAGS = "SpencerFrontendService.DescribeImageTags"

    __str__ = str.__str__


XAmzTargetDescribeImageTagsOrStr: TypeAlias = Annotated[
    XAmzTargetDescribeImageTags | str, open_enum_validator(XAmzTargetDescribeImageTags)
]
