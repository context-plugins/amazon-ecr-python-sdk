from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class XAmzTargetGetAuthorizationToken(str, Enum):
    AMAZON_EC2_CONTAINER_REGISTRY_V20150921_GET_AUTHORIZATION_TOKEN = "AmazonEC2ContainerRegistry_V20150921.GetAuthorizationToken"

    __str__ = str.__str__


XAmzTargetGetAuthorizationTokenOrStr: TypeAlias = Annotated[
    XAmzTargetGetAuthorizationToken | str, open_enum_validator(XAmzTargetGetAuthorizationToken)
]
