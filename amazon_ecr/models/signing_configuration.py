from __future__ import annotations

from typing_extensions import TypedDict

from ..core import SdkBaseModel
from .signing_rule import SigningRule, SigningRuleDict


class SigningConfiguration(SdkBaseModel):
    rules: list[SigningRule]
    """A list of signing rules. Each rule defines a signing profile and optional repository filters that determine which
    images are automatically signed. Maximum of 10 rules."""


class SigningConfigurationDict(TypedDict):
    rules: list[SigningRuleDict]
