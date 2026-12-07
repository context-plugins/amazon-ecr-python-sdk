from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .authorization_data import AuthorizationData, AuthorizationDataDict


class GetAuthorizationTokenResponse(SdkBaseModel):
    authorization_data: Optional[list[AuthorizationData]] = Field(default=UNSET, alias="authorizationData")
    """A list of authorization token data objects that correspond to the registryIds values in the request. The size of
    the authorization token returned by Amazon ECR is not fixed. We recommend that you don't make assumptions about the
    maximum size."""


class GetAuthorizationTokenResponseDict(TypedDict):
    authorization_data: NotRequired[list[AuthorizationDataDict]]
