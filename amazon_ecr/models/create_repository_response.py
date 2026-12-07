from __future__ import annotations

from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .repository import Repository, RepositoryDict


class CreateRepositoryResponse(SdkBaseModel):
    repository: Optional[Repository] = UNSET


class CreateRepositoryResponseDict(TypedDict):
    repository: NotRequired[RepositoryDict]
