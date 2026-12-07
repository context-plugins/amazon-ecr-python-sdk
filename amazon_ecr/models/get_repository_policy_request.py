from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel


class GetRepositoryPolicyRequest(SdkBaseModel):
    registry_id: Optional[str] = Field(default=UNSET, alias="registryId")
    """The Amazon Web Services account ID associated with the registry that contains the repository. If you do not
    specify a registry, the default registry is assumed."""

    repository_name: str = Field(alias="repositoryName")
    """The name of the repository with the policy to retrieve."""


class GetRepositoryPolicyRequestDict(TypedDict):
    registry_id: NotRequired[str]
    repository_name: str
