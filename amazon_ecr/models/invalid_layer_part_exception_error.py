from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel


class InvalidLayerPartExceptionError(SdkBaseModel):
    registry_id: Optional[str] = Field(default=UNSET, alias="registryId")
    """The registry ID associated with the exception."""

    repository_name: Optional[str] = Field(default=UNSET, alias="repositoryName")
    """The repository name associated with the exception."""

    upload_id: Optional[str] = Field(default=UNSET, alias="uploadId")
    """The upload ID associated with the exception."""

    last_valid_byte_received: Optional[int] = Field(default=UNSET, alias="lastValidByteReceived")
    """The last valid byte received from the layer part upload that is associated with the exception."""

    message: Optional[str] = UNSET
    """The error message associated with the exception."""


class InvalidLayerPartExceptionErrorDict(TypedDict):
    registry_id: NotRequired[str]
    repository_name: NotRequired[str]
    upload_id: NotRequired[str]
    last_valid_byte_received: NotRequired[int]
    message: NotRequired[str]
