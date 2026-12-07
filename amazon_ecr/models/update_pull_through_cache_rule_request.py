from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel


class UpdatePullThroughCacheRuleRequest(SdkBaseModel):
    registry_id: Optional[str] = Field(default=UNSET, alias="registryId")
    """The Amazon Web Services account ID associated with the registry associated with the pull through cache rule. If
    you do not specify a registry, the default registry is assumed."""

    ecr_repository_prefix: str = Field(alias="ecrRepositoryPrefix")
    """The repository name prefix to use when caching images from the source registry."""

    credential_arn: Optional[str] = Field(default=UNSET, alias="credentialArn")
    """The Amazon Resource Name (ARN) of the Amazon Web Services Secrets Manager secret that identifies the credentials
    to authenticate to the upstream registry."""

    custom_role_arn: Optional[str] = Field(default=UNSET, alias="customRoleArn")
    """Amazon Resource Name (ARN) of the IAM role to be assumed by Amazon ECR to authenticate to the ECR upstream
    registry. This role must be in the same account as the registry that you are configuring."""


class UpdatePullThroughCacheRuleRequestDict(TypedDict):
    registry_id: NotRequired[str]
    ecr_repository_prefix: str
    credential_arn: NotRequired[str]
    custom_role_arn: NotRequired[str]
