from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel


class RepositoryCatalogDataInput(SdkBaseModel):
    description: Optional[str] = UNSET
    """A short description of the contents of the repository. This text appears in both the image details and also when
    searching for repositories on the Amazon ECR Public Gallery."""

    architectures: Optional[list[str]] = UNSET
    """The system architecture that the images in the repository are compatible with. On the Amazon ECR Public Gallery,
    the following supported architectures appear as badges on the repository and are used as search filters. If an
    unsupported tag is added to your repository catalog data, it's associated with the repository and can be retrieved
    using the API but isn't discoverable in the Amazon ECR Public Gallery. ARM ARM 64 x86 x86-64"""

    operating_systems: Optional[list[str]] = Field(default=UNSET, alias="operatingSystems")
    """The operating systems that the images in the repository are compatible with. On the Amazon ECR Public Gallery,
    the following supported operating systems appear as badges on the repository and are used as search filters. If an
    unsupported tag is added to your repository catalog data, it's associated with the repository and can be retrieved
    using the API but isn't discoverable in the Amazon ECR Public Gallery. Linux Windows"""

    logo_image_blob: Optional[str] = Field(default=UNSET, alias="logoImageBlob")
    """The base64-encoded repository logo payload. The repository logo is only publicly visible in the Amazon ECR Public
    Gallery for verified accounts."""

    about_text: Optional[str] = Field(default=UNSET, alias="aboutText")
    """A detailed description of the contents of the repository. It's publicly visible in the Amazon ECR Public Gallery.
    The text must be in markdown format."""

    usage_text: Optional[str] = Field(default=UNSET, alias="usageText")
    """Detailed information about how to use the contents of the repository. It's publicly visible in the Amazon ECR
    Public Gallery. The usage text provides context, support information, and additional usage details for users of the
    repository. The text must be in markdown format."""


class RepositoryCatalogDataInputDict(TypedDict):
    description: NotRequired[str]
    architectures: NotRequired[list[str]]
    operating_systems: NotRequired[list[str]]
    logo_image_blob: NotRequired[str]
    about_text: NotRequired[str]
    usage_text: NotRequired[str]
