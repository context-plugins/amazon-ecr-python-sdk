from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel


class ValidatePullThroughCacheRuleResponse(SdkBaseModel):
    ecr_repository_prefix: Optional[str] = Field(default=UNSET, alias="ecrRepositoryPrefix")
    """The Amazon ECR repository prefix associated with the pull through cache rule."""

    registry_id: Optional[str] = Field(default=UNSET, alias="registryId")
    """The registry ID associated with the request."""

    upstream_registry_url: Optional[str] = Field(default=UNSET, alias="upstreamRegistryUrl")
    """The upstream registry URL associated with the pull through cache rule."""

    credential_arn: Optional[str] = Field(default=UNSET, alias="credentialArn")
    """The Amazon Resource Name (ARN) of the Amazon Web Services Secrets Manager secret associated with the pull through
    cache rule."""

    custom_role_arn: Optional[str] = Field(default=UNSET, alias="customRoleArn")
    """The ARN of the IAM role associated with the pull through cache rule."""

    upstream_repository_prefix: Optional[str] = Field(default=UNSET, alias="upstreamRepositoryPrefix")
    """The upstream repository prefix associated with the pull through cache rule."""

    is_valid: Optional[bool] = Field(default=UNSET, alias="isValid")
    """Whether or not the pull through cache rule was validated. If true, Amazon ECR was able to reach the upstream
    registry and authentication was successful. If false, there was an issue and validation failed. The failure reason
    indicates the cause."""

    failure: Optional[str] = UNSET
    """The reason the validation failed. For more details about possible causes and how to address them, see Using pull
    through cache rules in the Amazon Elastic Container Registry User Guide."""


class ValidatePullThroughCacheRuleResponseDict(TypedDict):
    ecr_repository_prefix: NotRequired[str]
    registry_id: NotRequired[str]
    upstream_registry_url: NotRequired[str]
    credential_arn: NotRequired[str]
    custom_role_arn: NotRequired[str]
    upstream_repository_prefix: NotRequired[str]
    is_valid: NotRequired[bool]
    failure: NotRequired[str]
