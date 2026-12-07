from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel


class PutRegistryCatalogDataRequest(SdkBaseModel):
    display_name: Optional[str] = Field(default=UNSET, alias="displayName")
    """The display name for a public registry. The display name is shown as the repository author in the Amazon ECR
    Public Gallery. The registry display name is only publicly visible in the Amazon ECR Public Gallery for verified
    accounts."""


class PutRegistryCatalogDataRequestDict(TypedDict):
    display_name: NotRequired[str]
