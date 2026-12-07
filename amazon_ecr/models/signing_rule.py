from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .signing_repository_filter import SigningRepositoryFilter, SigningRepositoryFilterDict


class SigningRule(SdkBaseModel):
    signing_profile_arn: str = Field(alias="signingProfileArn")
    """The ARN of the Amazon Web Services Signer signing profile to use for signing images that match this rule. For
    more information about signing profiles, see Signing profiles in the Amazon Web Services Signer Developer Guide."""

    repository_filters: Optional[list[SigningRepositoryFilter]] = Field(default=UNSET, alias="repositoryFilters")
    """A list of repository filters that determine which repositories have their images signed on push. If no filters
    are specified, all images pushed to the registry are signed using the rule's signing profile. Maximum of 100 filters
    per rule."""


class SigningRuleDict(TypedDict):
    signing_profile_arn: str
    repository_filters: NotRequired[list[SigningRepositoryFilterDict]]
