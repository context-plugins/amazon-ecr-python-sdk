from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .enums.tag_status_lifecycle_policy_preview_filter import TagStatusLifecyclePolicyPreviewFilterOrStr


class LifecyclePolicyPreviewFilter(SdkBaseModel):
    tag_status: Optional[TagStatusLifecyclePolicyPreviewFilterOrStr] = Field(default=UNSET, alias="tagStatus")
    """The tag status of the image."""


class LifecyclePolicyPreviewFilterDict(TypedDict):
    tag_status: NotRequired[TagStatusLifecyclePolicyPreviewFilterOrStr]
