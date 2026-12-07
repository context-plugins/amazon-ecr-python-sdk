from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class XAmzTargetDescribeRepositoryCreationTemplates(str, Enum):
    AMAZON_EC2_CONTAINER_REGISTRY_V20150921_DESCRIBE_REPOSITORY_CREATION_TEMPLATES = "AmazonEC2ContainerRegistry_V20150921.DescribeRepositoryCreationTemplates"

    __str__ = str.__str__


XAmzTargetDescribeRepositoryCreationTemplatesOrStr: TypeAlias = Annotated[
    XAmzTargetDescribeRepositoryCreationTemplates | str,
    open_enum_validator(XAmzTargetDescribeRepositoryCreationTemplates),
]
