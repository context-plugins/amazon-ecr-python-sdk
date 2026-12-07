from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel


class GetDownloadUrlForLayerResponse(SdkBaseModel):
    download_url: Optional[str] = Field(default=UNSET, alias="downloadUrl")
    """The pre-signed Amazon S3 download URL for the requested layer."""

    layer_digest: Optional[str] = Field(default=UNSET, alias="layerDigest")
    """The digest of the image layer to download."""


class GetDownloadUrlForLayerResponseDict(TypedDict):
    download_url: NotRequired[str]
    layer_digest: NotRequired[str]
