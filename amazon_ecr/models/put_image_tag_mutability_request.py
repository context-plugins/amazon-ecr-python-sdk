from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .enums.image_tag_mutability_amazon_elastic_container_registry_operations_api import (
    ImageTagMutabilityAmazonElasticContainerRegistryOperationsApiOrStr,
)
from .image_tag_mutability_exclusion_filter import (
    ImageTagMutabilityExclusionFilter,
    ImageTagMutabilityExclusionFilterDict,
)


class PutImageTagMutabilityRequest(SdkBaseModel):
    registry_id: Optional[str] = Field(default=UNSET, alias="registryId")
    """The Amazon Web Services account ID associated with the registry that contains the repository in which to update
    the image tag mutability settings. If you do not specify a registry, the default registry is assumed."""

    repository_name: str = Field(alias="repositoryName")
    """The name of the repository in which to update the image tag mutability settings."""

    image_tag_mutability: ImageTagMutabilityAmazonElasticContainerRegistryOperationsApiOrStr = Field(
        alias="imageTagMutability"
    )
    """The tag mutability setting for the repository. If MUTABLE is specified, image tags can be overwritten. If
    IMMUTABLE is specified, all image tags within the repository will be immutable which will prevent them from being
    overwritten."""

    image_tag_mutability_exclusion_filters: Optional[list[ImageTagMutabilityExclusionFilter]] = Field(
        default=UNSET, alias="imageTagMutabilityExclusionFilters"
    )
    """A list of filters that specify which image tags should be excluded from the image tag mutability setting being
    applied."""


class PutImageTagMutabilityRequestDict(TypedDict):
    registry_id: NotRequired[str]
    repository_name: str
    image_tag_mutability: ImageTagMutabilityAmazonElasticContainerRegistryOperationsApiOrStr
    image_tag_mutability_exclusion_filters: NotRequired[list[ImageTagMutabilityExclusionFilterDict]]
