from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .enums.encryption_type import EncryptionTypeOrStr


class EncryptionConfiguration(SdkBaseModel):
    encryption_type: EncryptionTypeOrStr = Field(alias="encryptionType")
    """The encryption type to use. If you use the KMS encryption type, the contents of the repository will be encrypted
    using server-side encryption with Key Management Service key stored in KMS. When you use KMS to encrypt your data,
    you can either use the default Amazon Web Services managed KMS key for Amazon ECR, or specify your own KMS key,
    which you already created. If you use the KMS_DSSE encryption type, the contents of the repository will be encrypted
    with two layers of encryption using server-side encryption with the KMS Management Service key stored in KMS.
    Similar to the KMS encryption typ"""

    kms_key: Optional[str] = Field(default=UNSET, alias="kmsKey")
    """If you use the KMS encryption type, specify the KMS key to use for encryption. The alias, key ID, or full ARN of
    the KMS key can be specified. The key must exist in the same Region as the repository. If no key is specified, the
    default Amazon Web Services managed KMS key for Amazon ECR will be used."""


class EncryptionConfigurationDict(TypedDict):
    encryption_type: EncryptionTypeOrStr
    kms_key: NotRequired[str]
