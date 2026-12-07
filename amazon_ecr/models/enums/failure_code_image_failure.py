from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class FailureCodeImageFailure(str, Enum):
    """The code associated with the failure."""

    INVALID_IMAGE_DIGEST = "InvalidImageDigest"
    INVALID_IMAGE_TAG = "InvalidImageTag"
    IMAGE_TAG_DOES_NOT_MATCH_DIGEST = "ImageTagDoesNotMatchDigest"
    IMAGE_NOT_FOUND = "ImageNotFound"
    MISSING_DIGEST_AND_TAG = "MissingDigestAndTag"
    IMAGE_REFERENCED_BY_MANIFEST_LIST = "ImageReferencedByManifestList"
    KMS_ERROR = "KmsError"
    UPSTREAM_ACCESS_DENIED = "UpstreamAccessDenied"
    UPSTREAM_TOO_MANY_REQUESTS = "UpstreamTooManyRequests"
    UPSTREAM_UNAVAILABLE = "UpstreamUnavailable"
    IMAGE_INACCESSIBLE = "ImageInaccessible"

    __str__ = str.__str__


FailureCodeImageFailureOrStr: TypeAlias = Annotated[
    FailureCodeImageFailure | str, open_enum_validator(FailureCodeImageFailure)
]
