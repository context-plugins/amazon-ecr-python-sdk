from __future__ import annotations

from pydantic import Field
from typing_extensions import TypedDict

from ..core import SdkBaseModel
from .registry_catalog_data import RegistryCatalogData, RegistryCatalogDataDict


class GetRegistryCatalogDataResponse(SdkBaseModel):
    registry_catalog_data: RegistryCatalogData = Field(alias="registryCatalogData")


class GetRegistryCatalogDataResponseDict(TypedDict):
    registry_catalog_data: RegistryCatalogDataDict
