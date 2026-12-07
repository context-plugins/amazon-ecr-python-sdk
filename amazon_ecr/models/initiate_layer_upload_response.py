from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel


class InitiateLayerUploadResponse(SdkBaseModel):
    upload_id: Optional[str] = Field(default=UNSET, alias="uploadId")
    """The upload ID for the layer upload. This parameter is passed to further UploadLayerPart and CompleteLayerUpload
    operations."""

    part_size: Optional[int] = Field(default=UNSET, alias="partSize")
    """The size, in bytes, that Amazon ECR expects future layer part uploads to be."""


class InitiateLayerUploadResponseDict(TypedDict):
    upload_id: NotRequired[str]
    part_size: NotRequired[int]
