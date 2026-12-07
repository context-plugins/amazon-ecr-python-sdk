from __future__ import annotations

from pydantic import Field
from typing_extensions import TypedDict

from ..core import SdkBaseModel


class PutRegistryPolicyRequest(SdkBaseModel):
    policy_text: str = Field(alias="policyText")
    """The JSON policy text to apply to your registry. The policy text follows the same format as IAM policy text. For
    more information, see Registry permissions in the Amazon Elastic Container Registry User Guide."""


class PutRegistryPolicyRequestDict(TypedDict):
    policy_text: str
