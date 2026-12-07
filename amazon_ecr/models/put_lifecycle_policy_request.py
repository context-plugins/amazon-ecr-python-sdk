from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel


class PutLifecyclePolicyRequest(SdkBaseModel):
    registry_id: Optional[str] = Field(default=UNSET, alias="registryId")
    """The Amazon Web Services account ID associated with the registry that contains the repository. If you do not
    specify a registry, the default registry is assumed."""

    repository_name: str = Field(alias="repositoryName")
    """The name of the repository to receive the policy."""

    lifecycle_policy_text: str = Field(alias="lifecyclePolicyText")
    """The JSON repository policy text to apply to the repository."""


class PutLifecyclePolicyRequestDict(TypedDict):
    registry_id: NotRequired[str]
    repository_name: str
    lifecycle_policy_text: str
