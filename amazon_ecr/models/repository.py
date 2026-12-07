from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, RFC3339DateTime, SdkBaseModel
from .encryption_configuration import EncryptionConfiguration, EncryptionConfigurationDict
from .enums.image_tag_mutability_repository import ImageTagMutabilityRepositoryOrStr
from .image_scanning_configuration import ImageScanningConfiguration, ImageScanningConfigurationDict
from .image_tag_mutability_exclusion_filter import (
    ImageTagMutabilityExclusionFilter,
    ImageTagMutabilityExclusionFilterDict,
)


class Repository(SdkBaseModel):
    repository_arn: Optional[str] = Field(default=UNSET, alias="repositoryArn")
    """The Amazon Resource Name (ARN) that identifies the repository. The ARN contains the arn:aws:ecr namespace,
    followed by the region of the repository, Amazon Web Services account ID of the repository owner, and repository
    name. For example, arn:aws:ecr:region:012345678910:repository/repository-name."""

    registry_id: Optional[str] = Field(default=UNSET, alias="registryId")
    """The Amazon Web Services account ID associated with the registry that contains the repository."""

    repository_name: Optional[str] = Field(default=UNSET, alias="repositoryName")
    """The name of the repository."""

    repository_uri: Optional[str] = Field(default=UNSET, alias="repositoryUri")
    """The URI for the repository. You can use this URI for container image push and pull operations."""

    created_at: Optional[RFC3339DateTime] = Field(default=UNSET, alias="createdAt")
    """The date and time, in JavaScript date format, when the repository was created."""

    image_tag_mutability: Optional[ImageTagMutabilityRepositoryOrStr] = Field(default=UNSET, alias="imageTagMutability")
    """The tag mutability setting for the repository."""

    image_tag_mutability_exclusion_filters: Optional[list[ImageTagMutabilityExclusionFilter]] = Field(
        default=UNSET, alias="imageTagMutabilityExclusionFilters"
    )
    """A list of filters that specify which image tags are excluded from the repository's image tag mutability
    setting."""

    image_scanning_configuration: Optional[ImageScanningConfiguration] = Field(
        default=UNSET, alias="imageScanningConfiguration"
    )
    encryption_configuration: Optional[EncryptionConfiguration] = Field(default=UNSET, alias="encryptionConfiguration")


class RepositoryDict(TypedDict):
    repository_arn: NotRequired[str]
    registry_id: NotRequired[str]
    repository_name: NotRequired[str]
    repository_uri: NotRequired[str]
    created_at: NotRequired[RFC3339DateTime]
    image_tag_mutability: NotRequired[ImageTagMutabilityRepositoryOrStr]
    image_tag_mutability_exclusion_filters: NotRequired[list[ImageTagMutabilityExclusionFilterDict]]
    image_scanning_configuration: NotRequired[ImageScanningConfigurationDict]
    encryption_configuration: NotRequired[EncryptionConfigurationDict]
