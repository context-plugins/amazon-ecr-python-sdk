from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class ImageStatusAmazonElasticContainerRegistryOperationsApi(str, Enum):
    """The image status with which to filter your DescribeImages results. Valid values are ACTIVE, ARCHIVED, and
    ACTIVATING. If not specified, only images with ACTIVE status are returned."""

    ACTIVE = "ACTIVE"
    ARCHIVED = "ARCHIVED"
    ACTIVATING = "ACTIVATING"
    ANY = "ANY"

    __str__ = str.__str__


ImageStatusAmazonElasticContainerRegistryOperationsApiOrStr: TypeAlias = Annotated[
    ImageStatusAmazonElasticContainerRegistryOperationsApi | str,
    open_enum_validator(ImageStatusAmazonElasticContainerRegistryOperationsApi),
]
