from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .repository_catalog_data_input import RepositoryCatalogDataInput, RepositoryCatalogDataInputDict


class PutRepositoryCatalogDataRequest(SdkBaseModel):
    registry_id: Optional[str] = Field(default=UNSET, alias="registryId")
    """The Amazon Web Services account ID that's associated with the public registry the repository is in. If you do not
    specify a registry, the default public registry is assumed."""

    repository_name: str = Field(alias="repositoryName")
    """The name of the repository to create or update the catalog data for."""

    catalog_data: RepositoryCatalogDataInput = Field(alias="catalogData")


class PutRepositoryCatalogDataRequestDict(TypedDict):
    registry_id: NotRequired[str]
    repository_name: str
    catalog_data: RepositoryCatalogDataInputDict
