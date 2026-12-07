from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .enums.encryption_type_amazon_elastic_container_registry_repository_creation_template_api import (
    EncryptionTypeAmazonElasticContainerRegistryRepositoryCreationTemplateApiOrStr,
)


class EncryptionConfigurationForRepositoryCreationTemplate(SdkBaseModel):
    encryption_type: EncryptionTypeAmazonElasticContainerRegistryRepositoryCreationTemplateApiOrStr = Field(
        alias="encryptionType"
    )
    """The encryption type to use. If you use the KMS encryption type, the contents of the repository will be encrypted
    using server-side encryption with Key Management Service key stored in KMS. When you use KMS to encrypt your data,
    you can either use the default Amazon Web Services managed KMS key for Amazon ECR, or specify your own KMS key,
    which you already created. For more information, see Protecting data using server-side encryption with an KMS key
    stored in Key Management Service (SSE-KMS) in the Amazon Simple Storage Service Console Developer Guide. If you use
    the AES256 encryption type, Am"""

    kms_key: Optional[str] = Field(default=UNSET, alias="kmsKey")
    """If you use the KMS encryption type, specify the KMS key to use for encryption. The full ARN of the KMS key must
    be specified. The key must exist in the same Region as the repository. If no key is specified, the default Amazon
    Web Services managed KMS key for Amazon ECR will be used."""


class EncryptionConfigurationForRepositoryCreationTemplateDict(TypedDict):
    encryption_type: EncryptionTypeAmazonElasticContainerRegistryRepositoryCreationTemplateApiOrStr
    kms_key: NotRequired[str]
