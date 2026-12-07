from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class XAmzTargetDeleteRepositoryCreationTemplate(str, Enum):
    AMAZON_EC2_CONTAINER_REGISTRY_V20150921_DELETE_REPOSITORY_CREATION_TEMPLATE = "AmazonEC2ContainerRegistry_V20150921.DeleteRepositoryCreationTemplate"

    __str__ = str.__str__


XAmzTargetDeleteRepositoryCreationTemplateOrStr: TypeAlias = Annotated[
    XAmzTargetDeleteRepositoryCreationTemplate | str, open_enum_validator(XAmzTargetDeleteRepositoryCreationTemplate)
]
