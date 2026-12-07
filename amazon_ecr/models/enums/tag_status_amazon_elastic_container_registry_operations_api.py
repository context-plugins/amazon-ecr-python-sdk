from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class TagStatusAmazonElasticContainerRegistryOperationsApi(str, Enum):
    """The tag status with which to filter your DescribeImages results. You can filter results based on whether they are
    TAGGED or UNTAGGED."""

    TAGGED = "TAGGED"
    UNTAGGED = "UNTAGGED"
    ANY = "ANY"

    __str__ = str.__str__


TagStatusAmazonElasticContainerRegistryOperationsApiOrStr: TypeAlias = Annotated[
    TagStatusAmazonElasticContainerRegistryOperationsApi | str,
    open_enum_validator(TagStatusAmazonElasticContainerRegistryOperationsApi),
]
