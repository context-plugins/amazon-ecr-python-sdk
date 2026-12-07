from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel


class UploadLayerPartResponse(SdkBaseModel):
    registry_id: Optional[str] = Field(default=UNSET, alias="registryId")
    """The registry ID associated with the request."""

    repository_name: Optional[str] = Field(default=UNSET, alias="repositoryName")
    """The repository name associated with the request."""

    upload_id: Optional[str] = Field(default=UNSET, alias="uploadId")
    """The upload ID associated with the request."""

    last_byte_received: Optional[int] = Field(default=UNSET, alias="lastByteReceived")
    """The integer value of the last byte received in the request."""


class UploadLayerPartResponseDict(TypedDict):
    registry_id: NotRequired[str]
    repository_name: NotRequired[str]
    upload_id: NotRequired[str]
    last_byte_received: NotRequired[int]
