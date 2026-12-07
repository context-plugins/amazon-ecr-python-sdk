from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, RFC3339DateTime, SdkBaseModel
from .enums.storage_class import StorageClassOrStr
from .lifecycle_policy_rule_action import LifecyclePolicyRuleAction, LifecyclePolicyRuleActionDict


class LifecyclePolicyPreviewResult(SdkBaseModel):
    image_tags: Optional[list[str]] = Field(default=UNSET, alias="imageTags")
    """The list of tags associated with this image."""

    image_digest: Optional[str] = Field(default=UNSET, alias="imageDigest")
    """The sha256 digest of the image manifest."""

    image_pushed_at: Optional[RFC3339DateTime] = Field(default=UNSET, alias="imagePushedAt")
    """The date and time, expressed in standard JavaScript date format, at which the current image was pushed to the
    repository."""

    action: Optional[LifecyclePolicyRuleAction] = UNSET
    applied_rule_priority: Optional[int] = Field(default=UNSET, alias="appliedRulePriority")
    """The priority of the applied rule."""

    storage_class: Optional[StorageClassOrStr] = Field(default=UNSET, alias="storageClass")
    """The storage class of the image."""


class LifecyclePolicyPreviewResultDict(TypedDict):
    image_tags: NotRequired[list[str]]
    image_digest: NotRequired[str]
    image_pushed_at: NotRequired[RFC3339DateTime]
    action: NotRequired[LifecyclePolicyRuleActionDict]
    applied_rule_priority: NotRequired[int]
    storage_class: NotRequired[StorageClassOrStr]
