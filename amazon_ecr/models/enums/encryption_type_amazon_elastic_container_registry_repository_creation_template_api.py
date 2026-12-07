from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class EncryptionTypeAmazonElasticContainerRegistryRepositoryCreationTemplateApi(str, Enum):
    """The encryption type to use. If you use the KMS encryption type, the contents of the repository will be encrypted
    using server-side encryption with Key Management Service key stored in KMS. When you use KMS to encrypt your data,
    you can either use the default Amazon Web Services managed KMS key for Amazon ECR, or specify your own KMS key,
    which you already created. For more information, see Protecting data using server-side encryption with an KMS key
    stored in Key Management Service (SSE-KMS) in the Amazon Simple Storage Service Console Developer Guide. If you use
    the AES256 encryption type, Am"""

    AES256 = "AES256"
    KMS = "KMS"
    KMS_DSSE = "KMS_DSSE"

    __str__ = str.__str__


EncryptionTypeAmazonElasticContainerRegistryRepositoryCreationTemplateApiOrStr: TypeAlias = Annotated[
    EncryptionTypeAmazonElasticContainerRegistryRepositoryCreationTemplateApi | str,
    open_enum_validator(EncryptionTypeAmazonElasticContainerRegistryRepositoryCreationTemplateApi),
]
