from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class TagStatusLifecyclePolicyPreviewFilter(str, Enum):
    """The tag status of the image."""

    TAGGED = "TAGGED"
    UNTAGGED = "UNTAGGED"
    ANY = "ANY"

    __str__ = str.__str__


TagStatusLifecyclePolicyPreviewFilterOrStr: TypeAlias = Annotated[
    TagStatusLifecyclePolicyPreviewFilter | str, open_enum_validator(TagStatusLifecyclePolicyPreviewFilter)
]
