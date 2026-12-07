from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .encryption_configuration import EncryptionConfiguration, EncryptionConfigurationDict
from .enums.image_tag_mutability import ImageTagMutabilityOrStr
from .image_scanning_configuration import ImageScanningConfiguration, ImageScanningConfigurationDict
from .image_tag_mutability_exclusion_filter import (
    ImageTagMutabilityExclusionFilter,
    ImageTagMutabilityExclusionFilterDict,
)
from .tag_model import TagModel, TagModelDict


class CreateRepositoryRequest(SdkBaseModel):
    registry_id: Optional[str] = Field(default=UNSET, alias="registryId")
    """The Amazon Web Services account ID associated with the registry to create the repository. If you do not specify a
    registry, the default registry is assumed."""

    repository_name: str = Field(alias="repositoryName")
    """The name to use for the repository. The repository name may be specified on its own (such as nginx-web-app) or it
    can be prepended with a namespace to group the repository into a category (such as project-a/nginx-web-app). The
    repository name must start with a letter and can only contain lowercase letters, numbers, hyphens, underscores, and
    forward slashes."""

    tags: Optional[list[TagModel]] = UNSET
    """The metadata that you apply to the repository to help you categorize and organize them. Each tag consists of a
    key and an optional value, both of which you define. Tag keys can have a maximum character length of 128 characters,
    and tag values can have a maximum length of 256 characters."""

    image_tag_mutability: Optional[ImageTagMutabilityOrStr] = Field(default=UNSET, alias="imageTagMutability")
    """The tag mutability setting for the repository. If this parameter is omitted, the default setting of MUTABLE will
    be used which will allow image tags to be overwritten. If IMMUTABLE is specified, all image tags within the
    repository will be immutable which will prevent them from being overwritten."""

    image_tag_mutability_exclusion_filters: Optional[list[ImageTagMutabilityExclusionFilter]] = Field(
        default=UNSET, alias="imageTagMutabilityExclusionFilters"
    )
    """A list of filters that specify which image tags should be excluded from the repository's image tag mutability
    setting."""

    image_scanning_configuration: Optional[ImageScanningConfiguration] = Field(
        default=UNSET, alias="imageScanningConfiguration"
    )
    encryption_configuration: Optional[EncryptionConfiguration] = Field(default=UNSET, alias="encryptionConfiguration")


class CreateRepositoryRequestDict(TypedDict):
    registry_id: NotRequired[str]
    repository_name: str
    tags: NotRequired[list[TagModelDict]]
    image_tag_mutability: NotRequired[ImageTagMutabilityOrStr]
    image_tag_mutability_exclusion_filters: NotRequired[list[ImageTagMutabilityExclusionFilterDict]]
    image_scanning_configuration: NotRequired[ImageScanningConfigurationDict]
    encryption_configuration: NotRequired[EncryptionConfigurationDict]
