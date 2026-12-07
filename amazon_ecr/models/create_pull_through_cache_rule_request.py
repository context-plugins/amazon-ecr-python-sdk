from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .enums.upstream_registry import UpstreamRegistryOrStr


class CreatePullThroughCacheRuleRequest(SdkBaseModel):
    ecr_repository_prefix: str = Field(alias="ecrRepositoryPrefix")
    """The repository name prefix to use when caching images from the source registry. There is always an assumed /
    applied to the end of the prefix. If you specify ecr-public as the prefix, Amazon ECR treats that as ecr-public/."""

    upstream_registry_url: str = Field(alias="upstreamRegistryUrl")
    """The registry URL of the upstream public registry to use as the source for the pull through cache rule. The
    following is the syntax to use for each supported upstream registry. Amazon ECR (ecr) – .dkr.ecr..amazonaws.com
    Amazon ECR Public (ecr-public) – public.ecr.aws Docker Hub (docker-hub) – registry-1.docker.io GitHub Container
    Registry (github-container-registry) – ghcr.io GitLab Container Registry (gitlab-container-registry) –
    registry.gitlab.com Kubernetes (k8s) – registry.k8s.io Microsoft Azure Container Registry (azure-container-registry)
    – .azurecr.io Quay (quay) – quay.io"""

    registry_id: Optional[str] = Field(default=UNSET, alias="registryId")
    """The Amazon Web Services account ID associated with the registry to create the pull through cache rule for. If you
    do not specify a registry, the default registry is assumed."""

    upstream_registry: Optional[UpstreamRegistryOrStr] = Field(default=UNSET, alias="upstreamRegistry")
    """The name of the upstream registry."""

    credential_arn: Optional[str] = Field(default=UNSET, alias="credentialArn")
    """The Amazon Resource Name (ARN) of the Amazon Web Services Secrets Manager secret that identifies the credentials
    to authenticate to the upstream registry."""

    custom_role_arn: Optional[str] = Field(default=UNSET, alias="customRoleArn")
    """Amazon Resource Name (ARN) of the IAM role to be assumed by Amazon ECR to authenticate to the ECR upstream
    registry. This role must be in the same account as the registry that you are configuring."""

    upstream_repository_prefix: Optional[str] = Field(default=UNSET, alias="upstreamRepositoryPrefix")
    """The repository name prefix of the upstream registry to match with the upstream repository name. When this field
    isn't specified, Amazon ECR will use the ROOT."""


class CreatePullThroughCacheRuleRequestDict(TypedDict):
    ecr_repository_prefix: str
    upstream_registry_url: str
    registry_id: NotRequired[str]
    upstream_registry: NotRequired[UpstreamRegistryOrStr]
    credential_arn: NotRequired[str]
    custom_role_arn: NotRequired[str]
    upstream_repository_prefix: NotRequired[str]
