from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, RFC3339DateTime, SdkBaseModel
from .encryption_configuration_for_repository_creation_template import (
    EncryptionConfigurationForRepositoryCreationTemplate,
    EncryptionConfigurationForRepositoryCreationTemplateDict,
)
from .enums.applied_for import AppliedForOrStr
from .enums.image_tag_mutability import ImageTagMutabilityOrStr
from .image_tag_mutability_exclusion_filter import (
    ImageTagMutabilityExclusionFilter,
    ImageTagMutabilityExclusionFilterDict,
)
from .tag_model import TagModel, TagModelDict


class RepositoryCreationTemplate(SdkBaseModel):
    prefix: Optional[str] = UNSET
    """The repository namespace prefix associated with the repository creation template."""

    description: Optional[str] = UNSET
    """The description associated with the repository creation template."""

    encryption_configuration: Optional[EncryptionConfigurationForRepositoryCreationTemplate] = Field(
        default=UNSET, alias="encryptionConfiguration"
    )
    resource_tags: Optional[list[TagModel]] = Field(default=UNSET, alias="resourceTags")
    """The metadata to apply to the repository to help you categorize and organize. Each tag consists of a key and an
    optional value, both of which you define. Tag keys can have a maximum character length of 128 characters, and tag
    values can have a maximum length of 256 characters."""

    image_tag_mutability: Optional[ImageTagMutabilityOrStr] = Field(default=UNSET, alias="imageTagMutability")
    """The tag mutability setting for the repository. If this parameter is omitted, the default setting of MUTABLE will
    be used which will allow image tags to be overwritten. If IMMUTABLE is specified, all image tags within the
    repository will be immutable which will prevent them from being overwritten."""

    image_tag_mutability_exclusion_filters: Optional[list[ImageTagMutabilityExclusionFilter]] = Field(
        default=UNSET, alias="imageTagMutabilityExclusionFilters"
    )
    """A list of filters that specify which image tags are excluded from the repository creation template's image tag
    mutability setting."""

    repository_policy: Optional[str] = Field(default=UNSET, alias="repositoryPolicy")
    """The repository policy to apply to repositories created using the template. A repository policy is a permissions
    policy associated with a repository to control access permissions."""

    lifecycle_policy: Optional[str] = Field(default=UNSET, alias="lifecyclePolicy")
    """The lifecycle policy to use for repositories created using the template."""

    applied_for: Optional[list[AppliedForOrStr]] = Field(default=UNSET, alias="appliedFor")
    """A list of enumerable Strings representing the repository creation scenarios that this template will apply
    towards. The supported scenarios are PULL_THROUGH_CACHE, REPLICATION, and CREATE_ON_PUSH"""

    custom_role_arn: Optional[str] = Field(default=UNSET, alias="customRoleArn")
    """The ARN of the role to be assumed by Amazon ECR. Amazon ECR will assume your supplied role when the customRoleArn
    is specified. When this field isn't specified, Amazon ECR will use the service-linked role for the repository
    creation template."""

    created_at: Optional[RFC3339DateTime] = Field(default=UNSET, alias="createdAt")
    """The date and time, in JavaScript date format, when the repository creation template was created."""

    updated_at: Optional[RFC3339DateTime] = Field(default=UNSET, alias="updatedAt")
    """The date and time, in JavaScript date format, when the repository creation template was last updated."""


class RepositoryCreationTemplateDict(TypedDict):
    prefix: NotRequired[str]
    description: NotRequired[str]
    encryption_configuration: NotRequired[EncryptionConfigurationForRepositoryCreationTemplateDict]
    resource_tags: NotRequired[list[TagModelDict]]
    image_tag_mutability: NotRequired[ImageTagMutabilityOrStr]
    image_tag_mutability_exclusion_filters: NotRequired[list[ImageTagMutabilityExclusionFilterDict]]
    repository_policy: NotRequired[str]
    lifecycle_policy: NotRequired[str]
    applied_for: NotRequired[list[AppliedForOrStr]]
    custom_role_arn: NotRequired[str]
    created_at: NotRequired[RFC3339DateTime]
    updated_at: NotRequired[RFC3339DateTime]
