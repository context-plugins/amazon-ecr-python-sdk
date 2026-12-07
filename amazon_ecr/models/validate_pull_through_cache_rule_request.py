from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel


class ValidatePullThroughCacheRuleRequest(SdkBaseModel):
    ecr_repository_prefix: str = Field(alias="ecrRepositoryPrefix")
    """The repository name prefix associated with the pull through cache rule."""

    registry_id: Optional[str] = Field(default=UNSET, alias="registryId")
    """The registry ID associated with the pull through cache rule. If you do not specify a registry, the default
    registry is assumed."""


class ValidatePullThroughCacheRuleRequestDict(TypedDict):
    ecr_repository_prefix: str
    registry_id: NotRequired[str]
