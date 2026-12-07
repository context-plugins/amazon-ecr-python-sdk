from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel


class UploadLayerPartRequest(SdkBaseModel):
    registry_id: Optional[str] = Field(default=UNSET, alias="registryId")
    """The Amazon Web Services account ID associated with the registry to which you are uploading layer parts. If you do
    not specify a registry, the default registry is assumed."""

    repository_name: str = Field(alias="repositoryName")
    """The name of the repository to which you are uploading layer parts."""

    upload_id: str = Field(alias="uploadId")
    """The upload ID from a previous InitiateLayerUpload operation to associate with the layer part upload."""

    part_first_byte: int = Field(alias="partFirstByte")
    """The position of the first byte of the layer part witin the overall image layer."""

    part_last_byte: int = Field(alias="partLastByte")
    """The position of the last byte of the layer part within the overall image layer."""

    layer_part_blob: str = Field(alias="layerPartBlob")
    """The base64-encoded layer part payload."""


class UploadLayerPartRequestDict(TypedDict):
    registry_id: NotRequired[str]
    repository_name: str
    upload_id: str
    part_first_byte: int
    part_last_byte: int
    layer_part_blob: str
