from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class EncryptionType(str, Enum):
    """The encryption type to use. If you use the KMS encryption type, the contents of the repository will be encrypted
    using server-side encryption with Key Management Service key stored in KMS. When you use KMS to encrypt your data,
    you can either use the default Amazon Web Services managed KMS key for Amazon ECR, or specify your own KMS key,
    which you already created. If you use the KMS_DSSE encryption type, the contents of the repository will be encrypted
    with two layers of encryption using server-side encryption with the KMS Management Service key stored in KMS.
    Similar to the KMS encryption typ"""

    AES256 = "AES256"
    KMS = "KMS"
    KMS_DSSE = "KMS_DSSE"

    __str__ = str.__str__


EncryptionTypeOrStr: TypeAlias = Annotated[EncryptionType | str, open_enum_validator(EncryptionType)]
