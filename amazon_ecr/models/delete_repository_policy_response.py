from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel


class DeleteRepositoryPolicyResponse(SdkBaseModel):
    registry_id: Optional[str] = Field(default=UNSET, alias="registryId")
    """The registry ID associated with the request."""

    repository_name: Optional[str] = Field(default=UNSET, alias="repositoryName")
    """The repository name associated with the request."""

    policy_text: Optional[str] = Field(default=UNSET, alias="policyText")
    """The JSON repository policy that was deleted from the repository."""


class DeleteRepositoryPolicyResponseDict(TypedDict):
    registry_id: NotRequired[str]
    repository_name: NotRequired[str]
    policy_text: NotRequired[str]
