from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .enums.target_storage_class import TargetStorageClassOrStr
from .enums.type import TypeOrStr


class LifecyclePolicyRuleAction(SdkBaseModel):
    type_: Optional[TypeOrStr] = Field(default=UNSET, alias="type")
    """The type of action to be taken."""

    target_storage_class: Optional[TargetStorageClassOrStr] = Field(default=UNSET, alias="targetStorageClass")
    """The target storage class for the action. This is only present when the type is TRANSITION."""


class LifecyclePolicyRuleActionDict(TypedDict):
    type_: NotRequired[TypeOrStr]
    target_storage_class: NotRequired[TargetStorageClassOrStr]
