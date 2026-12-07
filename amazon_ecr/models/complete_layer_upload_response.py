from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel


class CompleteLayerUploadResponse(SdkBaseModel):
    registry_id: Optional[str] = Field(default=UNSET, alias="registryId")
    """The registry ID associated with the request."""

    repository_name: Optional[str] = Field(default=UNSET, alias="repositoryName")
    """The repository name associated with the request."""

    upload_id: Optional[str] = Field(default=UNSET, alias="uploadId")
    """The upload ID associated with the layer."""

    layer_digest: Optional[str] = Field(default=UNSET, alias="layerDigest")
    """The sha256 digest of the image layer."""


class CompleteLayerUploadResponseDict(TypedDict):
    registry_id: NotRequired[str]
    repository_name: NotRequired[str]
    upload_id: NotRequired[str]
    layer_digest: NotRequired[str]
