from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .enums.image_tag_mutability_put_image_tag_mutability_response import (
    ImageTagMutabilityPutImageTagMutabilityResponseOrStr,
)
from .image_tag_mutability_exclusion_filter import (
    ImageTagMutabilityExclusionFilter,
    ImageTagMutabilityExclusionFilterDict,
)


class PutImageTagMutabilityResponse(SdkBaseModel):
    registry_id: Optional[str] = Field(default=UNSET, alias="registryId")
    """The registry ID associated with the request."""

    repository_name: Optional[str] = Field(default=UNSET, alias="repositoryName")
    """The repository name associated with the request."""

    image_tag_mutability: Optional[ImageTagMutabilityPutImageTagMutabilityResponseOrStr] = Field(
        default=UNSET, alias="imageTagMutability"
    )
    """The image tag mutability setting for the repository."""

    image_tag_mutability_exclusion_filters: Optional[list[ImageTagMutabilityExclusionFilter]] = Field(
        default=UNSET, alias="imageTagMutabilityExclusionFilters"
    )
    """The list of filters that specify which image tags are excluded from the repository's image tag mutability
    setting."""


class PutImageTagMutabilityResponseDict(TypedDict):
    registry_id: NotRequired[str]
    repository_name: NotRequired[str]
    image_tag_mutability: NotRequired[ImageTagMutabilityPutImageTagMutabilityResponseOrStr]
    image_tag_mutability_exclusion_filters: NotRequired[list[ImageTagMutabilityExclusionFilterDict]]
