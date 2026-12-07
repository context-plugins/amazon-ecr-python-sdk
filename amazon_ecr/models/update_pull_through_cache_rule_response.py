from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, RFC3339DateTime, SdkBaseModel


class UpdatePullThroughCacheRuleResponse(SdkBaseModel):
    ecr_repository_prefix: Optional[str] = Field(default=UNSET, alias="ecrRepositoryPrefix")
    """The Amazon ECR repository prefix associated with the pull through cache rule."""

    registry_id: Optional[str] = Field(default=UNSET, alias="registryId")
    """The registry ID associated with the request."""

    updated_at: Optional[RFC3339DateTime] = Field(default=UNSET, alias="updatedAt")
    """The date and time, in JavaScript date format, when the pull through cache rule was updated."""

    credential_arn: Optional[str] = Field(default=UNSET, alias="credentialArn")
    """The Amazon Resource Name (ARN) of the Amazon Web Services Secrets Manager secret associated with the pull through
    cache rule."""

    custom_role_arn: Optional[str] = Field(default=UNSET, alias="customRoleArn")
    """The ARN of the IAM role associated with the pull through cache rule."""

    upstream_repository_prefix: Optional[str] = Field(default=UNSET, alias="upstreamRepositoryPrefix")
    """The upstream repository prefix associated with the pull through cache rule."""


class UpdatePullThroughCacheRuleResponseDict(TypedDict):
    ecr_repository_prefix: NotRequired[str]
    registry_id: NotRequired[str]
    updated_at: NotRequired[RFC3339DateTime]
    credential_arn: NotRequired[str]
    custom_role_arn: NotRequired[str]
    upstream_repository_prefix: NotRequired[str]
