from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .repository_catalog_data import RepositoryCatalogData, RepositoryCatalogDataDict


class GetRepositoryCatalogDataResponse(SdkBaseModel):
    catalog_data: Optional[RepositoryCatalogData] = Field(default=UNSET, alias="catalogData")


class GetRepositoryCatalogDataResponseDict(TypedDict):
    catalog_data: NotRequired[RepositoryCatalogDataDict]
