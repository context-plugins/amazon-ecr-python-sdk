from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel


class GetRepositoryCatalogDataRequest(SdkBaseModel):
    registry_id: Optional[str] = Field(default=UNSET, alias="registryId")
    """The Amazon Web Services account ID that's associated with the registry that contains the repositories to be
    described. If you do not specify a registry, the default public registry is assumed."""

    repository_name: str = Field(alias="repositoryName")
    """The name of the repository to retrieve the catalog metadata for."""


class GetRepositoryCatalogDataRequestDict(TypedDict):
    registry_id: NotRequired[str]
    repository_name: str
