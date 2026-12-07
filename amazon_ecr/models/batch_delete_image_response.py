from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .image_failure_amazon_elastic_container_registry_operations_api import (
    ImageFailureAmazonElasticContainerRegistryOperationsApi,
    ImageFailureAmazonElasticContainerRegistryOperationsApiDict,
)
from .image_identifier import ImageIdentifier, ImageIdentifierDict


class BatchDeleteImageResponse(SdkBaseModel):
    image_ids: Optional[list[ImageIdentifier]] = Field(default=UNSET, alias="imageIds")
    """The image IDs of the deleted images."""

    failures: Optional[list[ImageFailureAmazonElasticContainerRegistryOperationsApi]] = UNSET
    """Any failures associated with the call."""


class BatchDeleteImageResponseDict(TypedDict):
    image_ids: NotRequired[list[ImageIdentifierDict]]
    failures: NotRequired[list[ImageFailureAmazonElasticContainerRegistryOperationsApiDict]]
