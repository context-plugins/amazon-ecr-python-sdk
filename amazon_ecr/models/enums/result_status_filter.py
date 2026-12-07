from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class ResultStatusFilter(str, Enum):
    """The status used to filter the returned results. Each result has a status of COMPLETE or FAILED. If you omit this
    parameter, results with both statuses are returned."""

    COMPLETE = "COMPLETE"
    FAILED = "FAILED"

    __str__ = str.__str__


ResultStatusFilterOrStr: TypeAlias = Annotated[ResultStatusFilter | str, open_enum_validator(ResultStatusFilter)]
