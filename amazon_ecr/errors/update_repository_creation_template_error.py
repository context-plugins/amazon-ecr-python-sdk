from __future__ import annotations

from dataclasses import dataclass
from typing import Final, TypeAlias

from ..core import ErrorMapper, RawError

UpdateRepositoryCreationTemplateErrorBody: TypeAlias = RawError


@dataclass(frozen=True, slots=True)
class _UpdateRepositoryCreationTemplateError:
    def map(self, status_code: int, content: bytes) -> UpdateRepositoryCreationTemplateErrorBody:
        match status_code:
            case 400 | 500:
                return RawError(status_code, content)
            case _:
                return RawError(status_code, content)


update_repository_creation_template_error_mapper: Final[
    ErrorMapper[UpdateRepositoryCreationTemplateErrorBody]
] = _UpdateRepositoryCreationTemplateError()
