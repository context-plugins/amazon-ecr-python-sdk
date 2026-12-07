from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel


class DeletePullThroughCacheRuleRequest(SdkBaseModel):
    ecr_repository_prefix: str = Field(alias="ecrRepositoryPrefix")
    """The Amazon ECR repository prefix associated with the pull through cache rule to delete."""

    registry_id: Optional[str] = Field(default=UNSET, alias="registryId")
    """The Amazon Web Services account ID associated with the registry that contains the pull through cache rule. If you
    do not specify a registry, the default registry is assumed."""


class DeletePullThroughCacheRuleRequestDict(TypedDict):
    ecr_repository_prefix: str
    registry_id: NotRequired[str]
