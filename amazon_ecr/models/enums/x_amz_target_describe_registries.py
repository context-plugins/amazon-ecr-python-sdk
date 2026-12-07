from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class XAmzTargetDescribeRegistries(str, Enum):
    SPENCER_FRONTEND_SERVICE_DESCRIBE_REGISTRIES = "SpencerFrontendService.DescribeRegistries"

    __str__ = str.__str__


XAmzTargetDescribeRegistriesOrStr: TypeAlias = Annotated[
    XAmzTargetDescribeRegistries | str, open_enum_validator(XAmzTargetDescribeRegistries)
]
