from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, RFC3339DateTime, SdkBaseModel
from .enums.upstream_registry_create_pull_through_cache_rule_response import (
    UpstreamRegistryCreatePullThroughCacheRuleResponseOrStr,
)


class CreatePullThroughCacheRuleResponse(SdkBaseModel):
    ecr_repository_prefix: Optional[str] = Field(default=UNSET, alias="ecrRepositoryPrefix")
    """The Amazon ECR repository prefix associated with the pull through cache rule."""

    upstream_registry_url: Optional[str] = Field(default=UNSET, alias="upstreamRegistryUrl")
    """The upstream registry URL associated with the pull through cache rule."""

    created_at: Optional[RFC3339DateTime] = Field(default=UNSET, alias="createdAt")
    """The date and time, in JavaScript date format, when the pull through cache rule was created."""

    registry_id: Optional[str] = Field(default=UNSET, alias="registryId")
    """The registry ID associated with the request."""

    upstream_registry: Optional[UpstreamRegistryCreatePullThroughCacheRuleResponseOrStr] = Field(
        default=UNSET, alias="upstreamRegistry"
    )
    """The name of the upstream registry associated with the pull through cache rule."""

    credential_arn: Optional[str] = Field(default=UNSET, alias="credentialArn")
    """The Amazon Resource Name (ARN) of the Amazon Web Services Secrets Manager secret associated with the pull through
    cache rule."""

    custom_role_arn: Optional[str] = Field(default=UNSET, alias="customRoleArn")
    """The ARN of the IAM role associated with the pull through cache rule."""

    upstream_repository_prefix: Optional[str] = Field(default=UNSET, alias="upstreamRepositoryPrefix")
    """The upstream repository prefix associated with the pull through cache rule."""


class CreatePullThroughCacheRuleResponseDict(TypedDict):
    ecr_repository_prefix: NotRequired[str]
    upstream_registry_url: NotRequired[str]
    created_at: NotRequired[RFC3339DateTime]
    registry_id: NotRequired[str]
    upstream_registry: NotRequired[UpstreamRegistryCreatePullThroughCacheRuleResponseOrStr]
    credential_arn: NotRequired[str]
    custom_role_arn: NotRequired[str]
    upstream_repository_prefix: NotRequired[str]
