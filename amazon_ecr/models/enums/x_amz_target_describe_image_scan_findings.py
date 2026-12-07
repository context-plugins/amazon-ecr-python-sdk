from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class XAmzTargetDescribeImageScanFindings(str, Enum):
    AMAZON_EC2_CONTAINER_REGISTRY_V20150921_DESCRIBE_IMAGE_SCAN_FINDINGS = "AmazonEC2ContainerRegistry_V20150921.DescribeImageScanFindings"

    __str__ = str.__str__


XAmzTargetDescribeImageScanFindingsOrStr: TypeAlias = Annotated[
    XAmzTargetDescribeImageScanFindings | str, open_enum_validator(XAmzTargetDescribeImageScanFindings)
]
