from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class XAmzTargetPutAccountSetting(str, Enum):
    AMAZON_EC2_CONTAINER_REGISTRY_V20150921_PUT_ACCOUNT_SETTING = "AmazonEC2ContainerRegistry_V20150921.PutAccountSetting"

    __str__ = str.__str__


XAmzTargetPutAccountSettingOrStr: TypeAlias = Annotated[
    XAmzTargetPutAccountSetting | str, open_enum_validator(XAmzTargetPutAccountSetting)
]
