from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, RFC3339DateTime, SdkBaseModel


class AuthorizationData(SdkBaseModel):
    authorization_token: Optional[str] = Field(default=UNSET, alias="authorizationToken")
    """A base64-encoded string that contains authorization data for the specified Amazon ECR registry. When the string
    is decoded, it is presented in the format user:password for private registry authentication using docker login."""

    expires_at: Optional[RFC3339DateTime] = Field(default=UNSET, alias="expiresAt")
    """The Unix time in seconds and milliseconds when the authorization token expires. Authorization tokens are valid
    for 12 hours."""

    proxy_endpoint: Optional[str] = Field(default=UNSET, alias="proxyEndpoint")
    """The registry URL to use for this authorization token in a docker login command. The Amazon ECR registry URL
    format is https://aws_account_id.dkr.ecr.region.amazonaws.com. For example,
    https://012345678910.dkr.ecr.us-east-1.amazonaws.com.."""


class AuthorizationDataDict(TypedDict):
    authorization_token: NotRequired[str]
    expires_at: NotRequired[RFC3339DateTime]
    proxy_endpoint: NotRequired[str]
