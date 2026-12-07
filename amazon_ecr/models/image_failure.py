from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .enums.failure_code import FailureCodeOrStr
from .image_identifier import ImageIdentifier, ImageIdentifierDict


class ImageFailure(SdkBaseModel):
    image_id: Optional[ImageIdentifier] = Field(default=UNSET, alias="imageId")
    failure_code: Optional[FailureCodeOrStr] = Field(default=UNSET, alias="failureCode")
    """The code associated with the failure."""

    failure_reason: Optional[str] = Field(default=UNSET, alias="failureReason")
    """The reason for the failure."""


class ImageFailureDict(TypedDict):
    image_id: NotRequired[ImageIdentifierDict]
    failure_code: NotRequired[FailureCodeOrStr]
    failure_reason: NotRequired[str]
