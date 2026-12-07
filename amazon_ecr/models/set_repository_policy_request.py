from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel


class SetRepositoryPolicyRequest(SdkBaseModel):
    registry_id: Optional[str] = Field(default=UNSET, alias="registryId")
    """The Amazon Web Services account ID associated with the registry that contains the repository. If you do not
    specify a registry, the default registry is assumed."""

    repository_name: str = Field(alias="repositoryName")
    """The name of the repository to receive the policy."""

    policy_text: str = Field(alias="policyText")
    """The JSON repository policy text to apply to the repository. For more information, see Amazon ECR repository
    policies in the Amazon Elastic Container Registry User Guide."""

    force: Optional[bool] = UNSET
    """If the policy you are attempting to set on a repository policy would prevent you from setting another policy in
    the future, you must force the SetRepositoryPolicy operation. This is intended to prevent accidental repository lock
    outs."""


class SetRepositoryPolicyRequestDict(TypedDict):
    registry_id: NotRequired[str]
    repository_name: str
    policy_text: str
    force: NotRequired[bool]
