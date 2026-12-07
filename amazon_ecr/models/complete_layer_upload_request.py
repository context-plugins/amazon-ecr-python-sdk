from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel


class CompleteLayerUploadRequest(SdkBaseModel):
    registry_id: Optional[str] = Field(default=UNSET, alias="registryId")
    """The Amazon Web Services account ID associated with the registry to which to upload layers. If you do not specify
    a registry, the default registry is assumed."""

    repository_name: str = Field(alias="repositoryName")
    """The name of the repository to associate with the image layer."""

    upload_id: str = Field(alias="uploadId")
    """The upload ID from a previous InitiateLayerUpload operation to associate with the image layer."""

    layer_digests: list[str] = Field(alias="layerDigests")
    """The sha256 digest of the image layer."""


class CompleteLayerUploadRequestDict(TypedDict):
    registry_id: NotRequired[str]
    repository_name: str
    upload_id: str
    layer_digests: list[str]
