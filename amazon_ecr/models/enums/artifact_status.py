from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class ArtifactStatus(str, Enum):
    """The status of the artifact. Valid values are ACTIVE, ARCHIVED, or ACTIVATING."""

    ACTIVE = "ACTIVE"
    ARCHIVED = "ARCHIVED"
    ACTIVATING = "ACTIVATING"

    __str__ = str.__str__


ArtifactStatusOrStr: TypeAlias = Annotated[ArtifactStatus | str, open_enum_validator(ArtifactStatus)]
