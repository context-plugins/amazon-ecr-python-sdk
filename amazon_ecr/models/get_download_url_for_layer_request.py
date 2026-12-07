from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel


class GetDownloadUrlForLayerRequest(SdkBaseModel):
    registry_id: Optional[str] = Field(default=UNSET, alias="registryId")
    """The Amazon Web Services account ID associated with the registry that contains the image layer to download. If you
    do not specify a registry, the default registry is assumed."""

    repository_name: str = Field(alias="repositoryName")
    """The name of the repository that is associated with the image layer to download."""

    layer_digest: str = Field(alias="layerDigest")
    """The digest of the image layer to download."""


class GetDownloadUrlForLayerRequestDict(TypedDict):
    registry_id: NotRequired[str]
    repository_name: str
    layer_digest: str
