from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .enums.layer_availability import LayerAvailabilityOrStr


class Layer(SdkBaseModel):
    layer_digest: Optional[str] = Field(default=UNSET, alias="layerDigest")
    """The sha256 digest of the image layer."""

    layer_availability: Optional[LayerAvailabilityOrStr] = Field(default=UNSET, alias="layerAvailability")
    """The availability status of the image layer."""

    layer_size: Optional[int] = Field(default=UNSET, alias="layerSize")
    """The size, in bytes, of the image layer."""

    media_type: Optional[str] = Field(default=UNSET, alias="mediaType")
    """The media type of the layer, such as application/vnd.docker.image.rootfs.diff.tar.gzip or
    application/vnd.oci.image.layer.v1.tar+gzip."""


class LayerDict(TypedDict):
    layer_digest: NotRequired[str]
    layer_availability: NotRequired[LayerAvailabilityOrStr]
    layer_size: NotRequired[int]
    media_type: NotRequired[str]
