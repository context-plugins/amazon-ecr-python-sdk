from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel


class RepositoryCatalogData(SdkBaseModel):
    description: Optional[str] = UNSET
    """The short description of the repository."""

    architectures: Optional[list[str]] = UNSET
    """The architecture tags that are associated with the repository. Only supported operating system tags appear
    publicly in the Amazon ECR Public Gallery. For more information, see RepositoryCatalogDataInput."""

    operating_systems: Optional[list[str]] = Field(default=UNSET, alias="operatingSystems")
    """The operating system tags that are associated with the repository. Only supported operating system tags appear
    publicly in the Amazon ECR Public Gallery. For more information, see RepositoryCatalogDataInput."""

    logo_url: Optional[str] = Field(default=UNSET, alias="logoUrl")
    """The URL that contains the logo that's associated with the repository."""

    about_text: Optional[str] = Field(default=UNSET, alias="aboutText")
    """The longform description of the contents of the repository. This text appears in the repository details on the
    Amazon ECR Public Gallery."""

    usage_text: Optional[str] = Field(default=UNSET, alias="usageText")
    """The longform usage details of the contents of the repository. The usage text provides context for users of the
    repository."""

    marketplace_certified: Optional[bool] = Field(default=UNSET, alias="marketplaceCertified")
    """Indicates whether the repository is certified by Amazon Web Services Marketplace."""


class RepositoryCatalogDataDict(TypedDict):
    description: NotRequired[str]
    architectures: NotRequired[list[str]]
    operating_systems: NotRequired[list[str]]
    logo_url: NotRequired[str]
    about_text: NotRequired[str]
    usage_text: NotRequired[str]
    marketplace_certified: NotRequired[bool]
