from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel


class StartLifecyclePolicyPreviewRequest(SdkBaseModel):
    registry_id: Optional[str] = Field(default=UNSET, alias="registryId")
    """The Amazon Web Services account ID associated with the registry that contains the repository. If you do not
    specify a registry, the default registry is assumed."""

    repository_name: str = Field(alias="repositoryName")
    """The name of the repository to be evaluated."""

    lifecycle_policy_text: Optional[str] = Field(default=UNSET, alias="lifecyclePolicyText")
    """The policy to be evaluated against. If you do not specify a policy, the current policy for the repository is
    used."""


class StartLifecyclePolicyPreviewRequestDict(TypedDict):
    registry_id: NotRequired[str]
    repository_name: str
    lifecycle_policy_text: NotRequired[str]
