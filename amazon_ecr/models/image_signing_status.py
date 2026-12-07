from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .enums.status_image_signing_status import StatusImageSigningStatusOrStr


class ImageSigningStatus(SdkBaseModel):
    signing_profile_arn: Optional[str] = Field(default=UNSET, alias="signingProfileArn")
    """The ARN of the Amazon Web Services Signer signing profile used to sign the image."""

    failure_code: Optional[str] = Field(default=UNSET, alias="failureCode")
    """The failure code, which is only present if status is FAILED."""

    failure_reason: Optional[str] = Field(default=UNSET, alias="failureReason")
    """A description of why signing the image failed. This field is only present if status is FAILED."""

    status: Optional[StatusImageSigningStatusOrStr] = UNSET
    """The image's signing status. Possible values are: IN_PROGRESS - Signing is currently in progress. COMPLETE - The
    signature was successfully generated. FAILED - Signing failed. See failureCode and failureReason for details."""


class ImageSigningStatusDict(TypedDict):
    signing_profile_arn: NotRequired[str]
    failure_code: NotRequired[str]
    failure_reason: NotRequired[str]
    status: NotRequired[StatusImageSigningStatusOrStr]
