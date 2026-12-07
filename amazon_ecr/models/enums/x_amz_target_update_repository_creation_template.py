from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class XAmzTargetUpdateRepositoryCreationTemplate(str, Enum):
    AMAZON_EC2_CONTAINER_REGISTRY_V20150921_UPDATE_REPOSITORY_CREATION_TEMPLATE = "AmazonEC2ContainerRegistry_V20150921.UpdateRepositoryCreationTemplate"

    __str__ = str.__str__


XAmzTargetUpdateRepositoryCreationTemplateOrStr: TypeAlias = Annotated[
    XAmzTargetUpdateRepositoryCreationTemplate | str, open_enum_validator(XAmzTargetUpdateRepositoryCreationTemplate)
]
