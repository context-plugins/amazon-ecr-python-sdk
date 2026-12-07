from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .enums.image_status_amazon_elastic_container_registry_operations_api import (
    ImageStatusAmazonElasticContainerRegistryOperationsApiOrStr,
)
from .enums.tag_status_amazon_elastic_container_registry_operations_api import (
    TagStatusAmazonElasticContainerRegistryOperationsApiOrStr,
)


class DescribeImagesFilter(SdkBaseModel):
    tag_status: Optional[TagStatusAmazonElasticContainerRegistryOperationsApiOrStr] = Field(
        default=UNSET, alias="tagStatus"
    )
    """The tag status with which to filter your DescribeImages results. You can filter results based on whether they are
    TAGGED or UNTAGGED."""

    image_status: Optional[ImageStatusAmazonElasticContainerRegistryOperationsApiOrStr] = Field(
        default=UNSET, alias="imageStatus"
    )
    """The image status with which to filter your DescribeImages results. Valid values are ACTIVE, ARCHIVED, and
    ACTIVATING. If not specified, only images with ACTIVE status are returned."""


class DescribeImagesFilterDict(TypedDict):
    tag_status: NotRequired[TagStatusAmazonElasticContainerRegistryOperationsApiOrStr]
    image_status: NotRequired[ImageStatusAmazonElasticContainerRegistryOperationsApiOrStr]
