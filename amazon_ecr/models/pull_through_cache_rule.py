from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, RFC3339DateTime, SdkBaseModel
from .enums.upstream_registry_pull_through_cache_rule import UpstreamRegistryPullThroughCacheRuleOrStr


class PullThroughCacheRule(SdkBaseModel):
    ecr_repository_prefix: Optional[str] = Field(default=UNSET, alias="ecrRepositoryPrefix")
    """The Amazon ECR repository prefix associated with the pull through cache rule."""

    upstream_registry_url: Optional[str] = Field(default=UNSET, alias="upstreamRegistryUrl")
    """The upstream registry URL associated with the pull through cache rule."""

    created_at: Optional[RFC3339DateTime] = Field(default=UNSET, alias="createdAt")
    """The date and time the pull through cache was created."""

    registry_id: Optional[str] = Field(default=UNSET, alias="registryId")
    """The Amazon Web Services account ID associated with the registry the pull through cache rule is associated
    with."""

    credential_arn: Optional[str] = Field(default=UNSET, alias="credentialArn")
    """The ARN of the Secrets Manager secret associated with the pull through cache rule."""

    custom_role_arn: Optional[str] = Field(default=UNSET, alias="customRoleArn")
    """The ARN of the IAM role associated with the pull through cache rule."""

    upstream_repository_prefix: Optional[str] = Field(default=UNSET, alias="upstreamRepositoryPrefix")
    """The upstream repository prefix associated with the pull through cache rule."""

    upstream_registry: Optional[UpstreamRegistryPullThroughCacheRuleOrStr] = Field(
        default=UNSET, alias="upstreamRegistry"
    )
    """The name of the upstream source registry associated with the pull through cache rule."""

    updated_at: Optional[RFC3339DateTime] = Field(default=UNSET, alias="updatedAt")
    """The date and time, in JavaScript date format, when the pull through cache rule was last updated."""


class PullThroughCacheRuleDict(TypedDict):
    ecr_repository_prefix: NotRequired[str]
    upstream_registry_url: NotRequired[str]
    created_at: NotRequired[RFC3339DateTime]
    registry_id: NotRequired[str]
    credential_arn: NotRequired[str]
    custom_role_arn: NotRequired[str]
    upstream_repository_prefix: NotRequired[str]
    upstream_registry: NotRequired[UpstreamRegistryPullThroughCacheRuleOrStr]
    updated_at: NotRequired[RFC3339DateTime]
