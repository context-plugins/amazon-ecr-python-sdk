from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .encryption_configuration_for_repository_creation_template import (
    EncryptionConfigurationForRepositoryCreationTemplate,
    EncryptionConfigurationForRepositoryCreationTemplateDict,
)
from .enums.applied_for import AppliedForOrStr
from .enums.image_tag_mutability_update_repository_creation_template_request import (
    ImageTagMutabilityUpdateRepositoryCreationTemplateRequestOrStr,
)
from .image_tag_mutability_exclusion_filter import (
    ImageTagMutabilityExclusionFilter,
    ImageTagMutabilityExclusionFilterDict,
)
from .tag_model import TagModel, TagModelDict


class UpdateRepositoryCreationTemplateRequest(SdkBaseModel):
    prefix: str
    """The repository namespace prefix that matches an existing repository creation template in the registry. All
    repositories created using this namespace prefix will have the settings defined in this template applied. For
    example, a prefix of prod would apply to all repositories beginning with prod/. This includes a repository named
    prod/team1 as well as a repository named prod/repository1. To apply a template to all repositories in your registry
    that don't have an associated creation template, you can use ROOT as the prefix."""

    description: Optional[str] = UNSET
    """A description for the repository creation template."""

    encryption_configuration: Optional[EncryptionConfigurationForRepositoryCreationTemplate] = Field(
        default=UNSET, alias="encryptionConfiguration"
    )
    resource_tags: Optional[list[TagModel]] = Field(default=UNSET, alias="resourceTags")
    """The metadata to apply to the repository to help you categorize and organize. Each tag consists of a key and an
    optional value, both of which you define. Tag keys can have a maximum character length of 128 characters, and tag
    values can have a maximum length of 256 characters."""

    image_tag_mutability: Optional[ImageTagMutabilityUpdateRepositoryCreationTemplateRequestOrStr] = Field(
        default=UNSET, alias="imageTagMutability"
    )
    """Updates the tag mutability setting for the repository. If this parameter is omitted, the default setting of
    MUTABLE will be used which will allow image tags to be overwritten. If IMMUTABLE is specified, all image tags within
    the repository will be immutable which will prevent them from being overwritten."""

    image_tag_mutability_exclusion_filters: Optional[list[ImageTagMutabilityExclusionFilter]] = Field(
        default=UNSET, alias="imageTagMutabilityExclusionFilters"
    )
    """A list of filters that specify which image tags should be excluded from the repository creation template's image
    tag mutability setting."""

    repository_policy: Optional[str] = Field(default=UNSET, alias="repositoryPolicy")
    """Updates the repository policy created using the template. A repository policy is a permissions policy associated
    with a repository to control access permissions."""

    lifecycle_policy: Optional[str] = Field(default=UNSET, alias="lifecyclePolicy")
    """Updates the lifecycle policy associated with the specified repository creation template."""

    applied_for: Optional[list[AppliedForOrStr]] = Field(default=UNSET, alias="appliedFor")
    """Updates the list of enumerable strings representing the Amazon ECR repository creation scenarios that this
    template will apply towards. The supported scenarios are PULL_THROUGH_CACHE, REPLICATION, and CREATE_ON_PUSH"""

    custom_role_arn: Optional[str] = Field(default=UNSET, alias="customRoleArn")
    """The ARN of the role to be assumed by Amazon ECR. This role must be in the same account as the registry that you
    are configuring. Amazon ECR will assume your supplied role when the customRoleArn is specified. When this field
    isn't specified, Amazon ECR will use the service-linked role for the repository creation template."""


class UpdateRepositoryCreationTemplateRequestDict(TypedDict):
    prefix: str
    description: NotRequired[str]
    encryption_configuration: NotRequired[EncryptionConfigurationForRepositoryCreationTemplateDict]
    resource_tags: NotRequired[list[TagModelDict]]
    image_tag_mutability: NotRequired[ImageTagMutabilityUpdateRepositoryCreationTemplateRequestOrStr]
    image_tag_mutability_exclusion_filters: NotRequired[list[ImageTagMutabilityExclusionFilterDict]]
    repository_policy: NotRequired[str]
    lifecycle_policy: NotRequired[str]
    applied_for: NotRequired[list[AppliedForOrStr]]
    custom_role_arn: NotRequired[str]
