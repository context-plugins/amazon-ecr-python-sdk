from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class ArtifactStatusListImageReferrersFilter(str, Enum):
    """The artifact status with which to filter your ListImageReferrers results. Valid values are ACTIVE, ARCHIVED,
    ACTIVATING, or ANY. If not specified, only artifacts with ACTIVE status are returned."""

    ACTIVE = "ACTIVE"
    ARCHIVED = "ARCHIVED"
    ACTIVATING = "ACTIVATING"
    ANY = "ANY"

    __str__ = str.__str__


ArtifactStatusListImageReferrersFilterOrStr: TypeAlias = Annotated[
    ArtifactStatusListImageReferrersFilter | str, open_enum_validator(ArtifactStatusListImageReferrersFilter)
]
