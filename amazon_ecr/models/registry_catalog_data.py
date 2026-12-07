from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel


class RegistryCatalogData(SdkBaseModel):
    display_name: Optional[str] = Field(default=UNSET, alias="displayName")
    """The display name for a public registry. This appears on the Amazon ECR Public Gallery. Only accounts that have
    the verified account badge can have a registry display name."""


class RegistryCatalogDataDict(TypedDict):
    display_name: NotRequired[str]
