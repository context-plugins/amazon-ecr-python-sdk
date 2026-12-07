from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class UpstreamRegistryCreatePullThroughCacheRuleResponse(str, Enum):
    """The name of the upstream registry associated with the pull through cache rule."""

    ECR = "ecr"
    ECR_PUBLIC = "ecr-public"
    QUAY = "quay"
    K8S = "k8s"
    DOCKER_HUB = "docker-hub"
    GITHUB_CONTAINER_REGISTRY = "github-container-registry"
    AZURE_CONTAINER_REGISTRY = "azure-container-registry"
    GITLAB_CONTAINER_REGISTRY = "gitlab-container-registry"
    CHAINGUARD = "chainguard"

    __str__ = str.__str__


UpstreamRegistryCreatePullThroughCacheRuleResponseOrStr: TypeAlias = Annotated[
    UpstreamRegistryCreatePullThroughCacheRuleResponse | str,
    open_enum_validator(UpstreamRegistryCreatePullThroughCacheRuleResponse),
]
