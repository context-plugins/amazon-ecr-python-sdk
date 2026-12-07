from __future__ import annotations

from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .repository import Repository, RepositoryDict


class DeleteRepositoryResponse(SdkBaseModel):
    repository: Optional[Repository] = UNSET


class DeleteRepositoryResponseDict(TypedDict):
    repository: NotRequired[RepositoryDict]
