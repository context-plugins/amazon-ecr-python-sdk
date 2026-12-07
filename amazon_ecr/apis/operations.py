from __future__ import annotations

from uuid import UUID, uuid4

from ..auth import AsyncAuthSchemes, AuthSchemes
from ..core import (
    ApiResult,
    AsyncRawClient,
    AsyncRequestOptionsOrDict,
    RawClient,
    RequestOptionsOrDict,
    SecuredRawResponse,
    async_empty_response,
    empty_response,
    param,
    unwrap,
)
from ..errors.batch_check_layer_availability_error import (
    BatchCheckLayerAvailabilityErrorBody,
    batch_check_layer_availability_error_mapper,
)
from ..errors.batch_delete_image_error import BatchDeleteImageErrorBody, batch_delete_image_error_mapper
from ..errors.batch_get_repository_scanning_configuration_error import (
    BatchGetRepositoryScanningConfigurationErrorBody,
    batch_get_repository_scanning_configuration_error_mapper,
)
from ..errors.complete_layer_upload_error import CompleteLayerUploadErrorBody, complete_layer_upload_error_mapper
from ..errors.describe_image_replication_status_error import (
    DescribeImageReplicationStatusErrorBody,
    describe_image_replication_status_error_mapper,
)
from ..errors.describe_image_scan_findings_error import (
    DescribeImageScanFindingsErrorBody,
    describe_image_scan_findings_error_mapper,
)
from ..errors.describe_image_signing_status_error import (
    DescribeImageSigningStatusErrorBody,
    describe_image_signing_status_error_mapper,
)
from ..errors.describe_image_tags_error import DescribeImageTagsErrorBody, describe_image_tags_error_mapper
from ..errors.describe_images_error import DescribeImagesErrorBody, describe_images_error_mapper
from ..errors.describe_registries_error import DescribeRegistriesErrorBody, describe_registries_error_mapper
from ..errors.describe_registry_error import DescribeRegistryErrorBody, describe_registry_error_mapper
from ..errors.describe_replication_backfill_results_error import (
    DescribeReplicationBackfillResultsErrorBody,
    describe_replication_backfill_results_error_mapper,
)
from ..errors.get_account_setting_error import GetAccountSettingErrorBody, get_account_setting_error_mapper
from ..errors.get_authorization_token_error import GetAuthorizationTokenErrorBody, get_authorization_token_error_mapper
from ..errors.get_download_url_for_layer_error import (
    GetDownloadUrlForLayerErrorBody,
    get_download_url_for_layer_error_mapper,
)
from ..errors.get_lifecycle_policy_preview_error import (
    GetLifecyclePolicyPreviewErrorBody,
    get_lifecycle_policy_preview_error_mapper,
)
from ..errors.get_registry_catalog_data_error import (
    GetRegistryCatalogDataErrorBody,
    get_registry_catalog_data_error_mapper,
)
from ..errors.get_registry_scanning_configuration_error import (
    GetRegistryScanningConfigurationErrorBody,
    get_registry_scanning_configuration_error_mapper,
)
from ..errors.get_repository_catalog_data_error import (
    GetRepositoryCatalogDataErrorBody,
    get_repository_catalog_data_error_mapper,
)
from ..errors.initiate_layer_upload_error import InitiateLayerUploadErrorBody, initiate_layer_upload_error_mapper
from ..errors.list_image_referrers_error import ListImageReferrersErrorBody, list_image_referrers_error_mapper
from ..errors.list_tags_for_resource_error import ListTagsForResourceErrorBody, list_tags_for_resource_error_mapper
from ..errors.put_account_setting_error import PutAccountSettingErrorBody, put_account_setting_error_mapper
from ..errors.put_image_scanning_configuration_error import (
    PutImageScanningConfigurationErrorBody,
    put_image_scanning_configuration_error_mapper,
)
from ..errors.put_image_tag_mutability_error import (
    PutImageTagMutabilityErrorBody,
    put_image_tag_mutability_error_mapper,
)
from ..errors.put_registry_catalog_data_error import (
    PutRegistryCatalogDataErrorBody,
    put_registry_catalog_data_error_mapper,
)
from ..errors.put_registry_scanning_configuration_error import (
    PutRegistryScanningConfigurationErrorBody,
    put_registry_scanning_configuration_error_mapper,
)
from ..errors.put_replication_configuration_error import (
    PutReplicationConfigurationErrorBody,
    put_replication_configuration_error_mapper,
)
from ..errors.put_repository_catalog_data_error import (
    PutRepositoryCatalogDataErrorBody,
    put_repository_catalog_data_error_mapper,
)
from ..errors.start_image_scan_error import StartImageScanErrorBody, start_image_scan_error_mapper
from ..errors.start_lifecycle_policy_preview_error import (
    StartLifecyclePolicyPreviewErrorBody,
    start_lifecycle_policy_preview_error_mapper,
)
from ..errors.tag_resource_error import TagResourceErrorBody, tag_resource_error_mapper
from ..errors.untag_resource_error import UntagResourceErrorBody, untag_resource_error_mapper
from ..errors.update_image_storage_class_error import (
    UpdateImageStorageClassErrorBody,
    update_image_storage_class_error_mapper,
)
from ..errors.upload_layer_part_error import UploadLayerPartErrorBody, upload_layer_part_error_mapper
from ..models.enums.x_amz_target_amazon_elastic_container_registry_operations_api import (
    XAmzTargetAmazonElasticContainerRegistryOperationsApiOrStr,
)
from ..models.enums.x_amz_target_batch_check_layer_availability import XAmzTargetBatchCheckLayerAvailabilityOrStr
from ..models.enums.x_amz_target_batch_delete_image import XAmzTargetBatchDeleteImageOrStr
from ..models.enums.x_amz_target_batch_get_repository_scanning_configuration import (
    XAmzTargetBatchGetRepositoryScanningConfigurationOrStr,
)
from ..models.enums.x_amz_target_describe_image_replication_status import XAmzTargetDescribeImageReplicationStatusOrStr
from ..models.enums.x_amz_target_describe_image_scan_findings import XAmzTargetDescribeImageScanFindingsOrStr
from ..models.enums.x_amz_target_describe_image_signing_status import XAmzTargetDescribeImageSigningStatusOrStr
from ..models.enums.x_amz_target_describe_image_tags import XAmzTargetDescribeImageTagsOrStr
from ..models.enums.x_amz_target_describe_images import XAmzTargetDescribeImagesOrStr
from ..models.enums.x_amz_target_describe_registries import XAmzTargetDescribeRegistriesOrStr
from ..models.enums.x_amz_target_describe_registry import XAmzTargetDescribeRegistryOrStr
from ..models.enums.x_amz_target_describe_replication_backfill_results import (
    XAmzTargetDescribeReplicationBackfillResultsOrStr,
)
from ..models.enums.x_amz_target_get_account_setting import XAmzTargetGetAccountSettingOrStr
from ..models.enums.x_amz_target_get_authorization_token import XAmzTargetGetAuthorizationTokenOrStr
from ..models.enums.x_amz_target_get_download_url_for_layer import XAmzTargetGetDownloadUrlForLayerOrStr
from ..models.enums.x_amz_target_get_lifecycle_policy_preview import XAmzTargetGetLifecyclePolicyPreviewOrStr
from ..models.enums.x_amz_target_get_registry_catalog_data import XAmzTargetGetRegistryCatalogDataOrStr
from ..models.enums.x_amz_target_get_registry_scanning_configuration import (
    XAmzTargetGetRegistryScanningConfigurationOrStr,
)
from ..models.enums.x_amz_target_get_repository_catalog_data import XAmzTargetGetRepositoryCatalogDataOrStr
from ..models.enums.x_amz_target_initiate_layer_upload import XAmzTargetInitiateLayerUploadOrStr
from ..models.enums.x_amz_target_list_image_referrers import XAmzTargetListImageReferrersOrStr
from ..models.enums.x_amz_target_list_tags_for_resource import XAmzTargetListTagsForResourceOrStr
from ..models.enums.x_amz_target_put_account_setting import XAmzTargetPutAccountSettingOrStr
from ..models.enums.x_amz_target_put_image_scanning_configuration import XAmzTargetPutImageScanningConfigurationOrStr
from ..models.enums.x_amz_target_put_image_tag_mutability import XAmzTargetPutImageTagMutabilityOrStr
from ..models.enums.x_amz_target_put_registry_catalog_data import XAmzTargetPutRegistryCatalogDataOrStr
from ..models.enums.x_amz_target_put_registry_scanning_configuration import (
    XAmzTargetPutRegistryScanningConfigurationOrStr,
)
from ..models.enums.x_amz_target_put_replication_configuration import XAmzTargetPutReplicationConfigurationOrStr
from ..models.enums.x_amz_target_put_repository_catalog_data import XAmzTargetPutRepositoryCatalogDataOrStr
from ..models.enums.x_amz_target_start_image_scan import XAmzTargetStartImageScanOrStr
from ..models.enums.x_amz_target_start_lifecycle_policy_preview import XAmzTargetStartLifecyclePolicyPreviewOrStr
from ..models.enums.x_amz_target_tag_resource import XAmzTargetTagResourceOrStr
from ..models.enums.x_amz_target_untag_resource import XAmzTargetUntagResourceOrStr
from ..models.enums.x_amz_target_update_image_storage_class import XAmzTargetUpdateImageStorageClassOrStr
from ..models.enums.x_amz_target_upload_layer_part import XAmzTargetUploadLayerPartOrStr
from ..server.server import Server


class Operations:
    def __init__(self, client: RawClient, server: Server, auth: AuthSchemes) -> None:
        self._with_raw_response = OperationsWithRawResponse(client, server, auth)

    def batch_check_layer_availability(
        self,
        x_amz_target: XAmzTargetBatchCheckLayerAvailabilityOrStr,
        *,
        request_options: RequestOptionsOrDict | None = None,
    ) -> None:
        """Checks the availability of one or more image layers in a repository. When an image is pushed to a repository,
        each image layer is checked to verify if it has been uploaded before. If it has been uploaded, then the image
        layer is skipped. This operation is used by the Amazon ECR proxy and is not generally used by customers for
        pulling and pushing images. In most cases, you should use the docker CLI to pull, tag, and push images.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: InvalidParameterException; RepositoryNotFoundException ServerException ``error`` is
                ``RawError``."""
        return unwrap(
            self._with_raw_response.batch_check_layer_availability(x_amz_target, request_options=request_options)
        )

    def batch_delete_image(
        self, x_amz_target: XAmzTargetBatchDeleteImageOrStr, *, request_options: RequestOptionsOrDict | None = None
    ) -> None:
        """Deletes a list of specified images within a repository. Images are specified with either an imageTag or
        imageDigest. You can remove a tag from an image by specifying the image's tag in your request. When you remove
        the last tag from an image, the image is deleted from your repository. You can completely delete an image (and
        all of its tags) by specifying the image's digest in your request.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: InvalidParameterException; RepositoryNotFoundException ServerException ``error`` is
                ``RawError``."""
        return unwrap(self._with_raw_response.batch_delete_image(x_amz_target, request_options=request_options))

    def batch_get_repository_scanning_configuration(
        self,
        x_amz_target: XAmzTargetBatchGetRepositoryScanningConfigurationOrStr,
        *,
        request_options: RequestOptionsOrDict | None = None,
    ) -> None:
        """Gets the scanning configuration for one or more repositories.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: InvalidParameterException; RepositoryNotFoundException; ValidationException ServerException
                ``error`` is ``RawError``."""
        return unwrap(
            self._with_raw_response.batch_get_repository_scanning_configuration(
                x_amz_target, request_options=request_options
            ),
        )

    def complete_layer_upload(
        self,
        x_amz_target: XAmzTargetAmazonElasticContainerRegistryOperationsApiOrStr,
        *,
        request_options: RequestOptionsOrDict | None = None,
    ) -> None:
        """Informs Amazon ECR that the image layer upload has completed for a specified registry, repository name, and
        upload ID. You can optionally provide a sha256 digest of the image layer for data validation purposes. When an
        image is pushed, the CompleteLayerUpload API is called once per each new image layer to verify that the upload
        has completed. This operation is used by the Amazon ECR proxy and is not generally used by customers for pulling
        and pushing images. In most cases, you should use the docker CLI to pull, tag, and push images.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: EmptyUploadException; InvalidLayerException; InvalidParameterException; KmsException;
                LayerAlreadyExistsException; LayerPartTooSmallException; RepositoryNotFoundException;
                UploadNotFoundException ServerException ``error`` is ``RawError``."""
        return unwrap(self._with_raw_response.complete_layer_upload(x_amz_target, request_options=request_options))

    def describe_image_replication_status(
        self,
        x_amz_target: XAmzTargetDescribeImageReplicationStatusOrStr,
        *,
        request_options: RequestOptionsOrDict | None = None,
    ) -> None:
        """Returns the replication status for a specified image.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: ImageNotFoundException; InvalidParameterException; RepositoryNotFoundException;
                ValidationException ServerException ``error`` is ``RawError``."""
        return unwrap(
            self._with_raw_response.describe_image_replication_status(x_amz_target, request_options=request_options)
        )

    def describe_image_scan_findings(
        self,
        x_amz_target: XAmzTargetDescribeImageScanFindingsOrStr,
        *,
        request_options: RequestOptionsOrDict | None = None,
    ) -> None:
        """Returns the scan findings for the specified image.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: ImageNotFoundException; InvalidParameterException; RepositoryNotFoundException;
                ScanNotFoundException; ValidationException ServerException ``error`` is ``RawError``."""
        return unwrap(
            self._with_raw_response.describe_image_scan_findings(x_amz_target, request_options=request_options)
        )

    def describe_image_signing_status(
        self,
        x_amz_target: XAmzTargetDescribeImageSigningStatusOrStr,
        *,
        request_options: RequestOptionsOrDict | None = None,
    ) -> None:
        """Returns the signing status for a specified image. If the image matched signing rules that reference different
        signing profiles, a status is returned for each profile. For more information, see Managed signing in the Amazon
        Elastic Container Registry User Guide.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: ImageNotFoundException; InvalidParameterException; RepositoryNotFoundException;
                ValidationException ServerException ``error`` is ``RawError``."""
        return unwrap(
            self._with_raw_response.describe_image_signing_status(x_amz_target, request_options=request_options)
        )

    def describe_image_tags(
        self, x_amz_target: XAmzTargetDescribeImageTagsOrStr, *, request_options: RequestOptionsOrDict | None = None
    ) -> None:
        """Returns the image tag details for a repository in a public registry.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: InvalidParameterException; RepositoryNotFoundException; UnsupportedCommandException
                ServerException ``error`` is ``RawError``."""
        return unwrap(self._with_raw_response.describe_image_tags(x_amz_target, request_options=request_options))

    def describe_images(
        self, x_amz_target: XAmzTargetDescribeImagesOrStr, *, request_options: RequestOptionsOrDict | None = None
    ) -> None:
        """Returns metadata about the images in a repository. Starting with Docker version 1.9, the Docker client
        compresses image layers before pushing them to a V2 Docker registry. The output of the docker images command
        shows the uncompressed image size. Therefore, Docker might return a larger image than the image shown in the
        Amazon Web Services Management Console. The new version of Amazon ECR Basic Scanning doesn't use the
        ImageDetail$imageScanFindingsSummary and ImageDetail$imageScanStatus attributes from the API response to return
        scan results. Use the DescribeImageScanFindings API instead. For more information about Amazon Web Services
        native basic scanning, see Scan images for software vulnerabilities in Amazon ECR.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: ImageNotFoundException; InvalidParameterException; RepositoryNotFoundException ServerException
                ``error`` is ``RawError``."""
        return unwrap(self._with_raw_response.describe_images(x_amz_target, request_options=request_options))

    def describe_registries(
        self, x_amz_target: XAmzTargetDescribeRegistriesOrStr, *, request_options: RequestOptionsOrDict | None = None
    ) -> None:
        """Returns details for a public registry.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: InvalidParameterException; UnsupportedCommandException ServerException ``error`` is
                ``RawError``."""
        return unwrap(self._with_raw_response.describe_registries(x_amz_target, request_options=request_options))

    def describe_registry(
        self, x_amz_target: XAmzTargetDescribeRegistryOrStr, *, request_options: RequestOptionsOrDict | None = None
    ) -> None:
        """Describes the settings for a registry. The replication configuration for a repository can be created or
        updated with the PutReplicationConfiguration API action.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: InvalidParameterException; ValidationException ServerException ``error`` is ``RawError``."""
        return unwrap(self._with_raw_response.describe_registry(x_amz_target, request_options=request_options))

    def describe_replication_backfill_results(
        self,
        x_amz_target: XAmzTargetDescribeReplicationBackfillResultsOrStr,
        *,
        request_options: RequestOptionsOrDict | None = None,
    ) -> None:
        """Returns the status, progress, and per-image results for a replication backfill. The backfill to describe is
        identified by the replicationBackfillId returned by the StartReplicationBackfill operation. The per-image
        results are available only after the replication backfill reaches a terminal status.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: InvalidParameterException; ReplicationBackfillNotFoundException; ValidationException
                ServerException ``error`` is ``RawError``."""
        return unwrap(
            self._with_raw_response.describe_replication_backfill_results(x_amz_target, request_options=request_options)
        )

    def get_account_setting(
        self, x_amz_target: XAmzTargetGetAccountSettingOrStr, *, request_options: RequestOptionsOrDict | None = None
    ) -> None:
        """Retrieves the account setting value for the specified setting name.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: InvalidParameterException; ValidationException ServerException ``error`` is ``RawError``."""
        return unwrap(self._with_raw_response.get_account_setting(x_amz_target, request_options=request_options))

    def get_authorization_token(
        self, x_amz_target: XAmzTargetGetAuthorizationTokenOrStr, *, request_options: RequestOptionsOrDict | None = None
    ) -> None:
        """Retrieves an authorization token. An authorization token represents your IAM authentication credentials and
        can be used to access any Amazon ECR registry that your IAM principal has access to. The authorization token is
        valid for 12 hours. The authorizationToken returned is a base64 encoded string that can be decoded and used in a
        docker login command to authenticate to a registry. The CLI offers an get-login-password command that simplifies
        the login process. For more information, see Registry authentication in the Amazon Elastic Container Registry
        User Guide.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: InvalidParameterException ServerException ``error`` is ``RawError``."""
        return unwrap(self._with_raw_response.get_authorization_token(x_amz_target, request_options=request_options))

    def get_download_url_for_layer(
        self,
        x_amz_target: XAmzTargetGetDownloadUrlForLayerOrStr,
        *,
        request_options: RequestOptionsOrDict | None = None,
    ) -> None:
        """Retrieves the pre-signed Amazon S3 download URL corresponding to an image layer. You can only get URLs for
        image layers that are referenced in an image. When an image is pulled, the GetDownloadUrlForLayer API is called
        once per image layer that is not already cached. This operation is used by the Amazon ECR proxy and is not
        generally used by customers for pulling and pushing images. In most cases, you should use the docker CLI to
        pull, tag, and push images.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: InvalidParameterException; LayerInaccessibleException; LayersNotFoundException;
                RepositoryNotFoundException; UnableToGetUpstreamLayerException ServerException ``error`` is
                ``RawError``."""
        return unwrap(self._with_raw_response.get_download_url_for_layer(x_amz_target, request_options=request_options))

    def get_lifecycle_policy_preview(
        self,
        x_amz_target: XAmzTargetGetLifecyclePolicyPreviewOrStr,
        *,
        request_options: RequestOptionsOrDict | None = None,
    ) -> None:
        """Retrieves the results of the lifecycle policy preview request for the specified repository.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: InvalidParameterException; LifecyclePolicyPreviewNotFoundException; RepositoryNotFoundException;
                ValidationException ServerException ``error`` is ``RawError``."""
        return unwrap(
            self._with_raw_response.get_lifecycle_policy_preview(x_amz_target, request_options=request_options)
        )

    def get_registry_catalog_data(
        self,
        x_amz_target: XAmzTargetGetRegistryCatalogDataOrStr,
        *,
        request_options: RequestOptionsOrDict | None = None,
    ) -> None:
        """Retrieves catalog metadata for a public registry.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: ServerException UnsupportedCommandException ``error`` is ``RawError``."""
        return unwrap(self._with_raw_response.get_registry_catalog_data(x_amz_target, request_options=request_options))

    def get_registry_scanning_configuration(
        self,
        x_amz_target: XAmzTargetGetRegistryScanningConfigurationOrStr,
        *,
        request_options: RequestOptionsOrDict | None = None,
    ) -> None:
        """Retrieves the scanning configuration for a registry.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: InvalidParameterException; ValidationException ServerException ``error`` is ``RawError``."""
        return unwrap(
            self._with_raw_response.get_registry_scanning_configuration(x_amz_target, request_options=request_options)
        )

    def get_repository_catalog_data(
        self,
        x_amz_target: XAmzTargetGetRepositoryCatalogDataOrStr,
        *,
        request_options: RequestOptionsOrDict | None = None,
    ) -> None:
        """Retrieve catalog metadata for a repository in a public registry. This metadata is displayed publicly in the
        Amazon ECR Public Gallery.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: InvalidParameterException; RepositoryCatalogDataNotFoundException; RepositoryNotFoundException;
                UnsupportedCommandException ServerException ``error`` is ``RawError``."""
        return unwrap(
            self._with_raw_response.get_repository_catalog_data(x_amz_target, request_options=request_options)
        )

    def initiate_layer_upload(
        self, x_amz_target: XAmzTargetInitiateLayerUploadOrStr, *, request_options: RequestOptionsOrDict | None = None
    ) -> None:
        """Notifies Amazon ECR that you intend to upload an image layer. When an image is pushed, the
        InitiateLayerUpload API is called once per image layer that has not already been uploaded. Whether or not an
        image layer has been uploaded is determined by the BatchCheckLayerAvailability API action. This operation is
        used by the Amazon ECR proxy and is not generally used by customers for pulling and pushing images. In most
        cases, you should use the docker CLI to pull, tag, and push images.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: InvalidParameterException; KmsException; RepositoryNotFoundException ServerException ``error`` is
                ``RawError``."""
        return unwrap(self._with_raw_response.initiate_layer_upload(x_amz_target, request_options=request_options))

    def list_image_referrers(
        self, x_amz_target: XAmzTargetListImageReferrersOrStr, *, request_options: RequestOptionsOrDict | None = None
    ) -> None:
        """Lists the artifacts associated with a specified subject image. The IAM principal invoking this operation must
        have the ecr:BatchGetImage permission.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: InvalidParameterException; RepositoryNotFoundException;
                UnableToListUpstreamImageReferrersException; ValidationException ServerException ``error`` is
                ``RawError``."""
        return unwrap(self._with_raw_response.list_image_referrers(x_amz_target, request_options=request_options))

    def list_tags_for_resource(
        self, x_amz_target: XAmzTargetListTagsForResourceOrStr, *, request_options: RequestOptionsOrDict | None = None
    ) -> None:
        """List the tags for an Amazon ECR resource.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: InvalidParameterException; RepositoryNotFoundException ServerException ``error`` is
                ``RawError``."""
        return unwrap(self._with_raw_response.list_tags_for_resource(x_amz_target, request_options=request_options))

    def put_account_setting(
        self, x_amz_target: XAmzTargetPutAccountSettingOrStr, *, request_options: RequestOptionsOrDict | None = None
    ) -> None:
        """Allows you to change the basic scan type version or registry policy scope.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: InvalidParameterException; LimitExceededException; ValidationException ServerException ``error``
                is ``RawError``."""
        return unwrap(self._with_raw_response.put_account_setting(x_amz_target, request_options=request_options))

    def put_image_scanning_configuration(
        self,
        x_amz_target: XAmzTargetPutImageScanningConfigurationOrStr,
        *,
        request_options: RequestOptionsOrDict | None = None,
    ) -> None:
        """The PutImageScanningConfiguration API is being deprecated, in favor of specifying the image scanning
        configuration at the registry level. For more information, see PutRegistryScanningConfiguration. Updates the
        image scanning configuration for the specified repository.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: InvalidParameterException; RepositoryNotFoundException; ValidationException ServerException
                ``error`` is ``RawError``."""
        return unwrap(
            self._with_raw_response.put_image_scanning_configuration(x_amz_target, request_options=request_options)
        )

    def put_image_tag_mutability(
        self, x_amz_target: XAmzTargetPutImageTagMutabilityOrStr, *, request_options: RequestOptionsOrDict | None = None
    ) -> None:
        """Updates the image tag mutability settings for the specified repository. For more information, see Image tag
        mutability in the Amazon Elastic Container Registry User Guide.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: InvalidParameterException; RepositoryNotFoundException ServerException ``error`` is
                ``RawError``."""
        return unwrap(self._with_raw_response.put_image_tag_mutability(x_amz_target, request_options=request_options))

    def put_registry_catalog_data(
        self,
        x_amz_target: XAmzTargetPutRegistryCatalogDataOrStr,
        *,
        request_options: RequestOptionsOrDict | None = None,
    ) -> None:
        """Create or update the catalog data for a public registry.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: InvalidParameterException; UnsupportedCommandException ServerException ``error`` is
                ``RawError``."""
        return unwrap(self._with_raw_response.put_registry_catalog_data(x_amz_target, request_options=request_options))

    def put_registry_scanning_configuration(
        self,
        x_amz_target: XAmzTargetPutRegistryScanningConfigurationOrStr,
        *,
        request_options: RequestOptionsOrDict | None = None,
    ) -> None:
        """Creates or updates the scanning configuration for your private registry.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: BlockedByOrganizationPolicyException; InvalidParameterException; ValidationException
                ServerException ``error`` is ``RawError``."""
        return unwrap(
            self._with_raw_response.put_registry_scanning_configuration(x_amz_target, request_options=request_options)
        )

    def put_replication_configuration(
        self,
        x_amz_target: XAmzTargetPutReplicationConfigurationOrStr,
        *,
        request_options: RequestOptionsOrDict | None = None,
    ) -> None:
        """Creates or updates the replication configuration for a registry. The existing replication configuration for a
        repository can be retrieved with the DescribeRegistry API action. The first time the PutReplicationConfiguration
        API is called, a service-linked IAM role is created in your account for the replication process. For more
        information, see Using service-linked roles for Amazon ECR in the Amazon Elastic Container Registry User Guide.
        For more information on the custom role for replication, see Creating an IAM role for replication. When
        configuring cross-account replication, the destination account must grant the source account permission to
        replicate. This permission is controlled using a registry permissions policy. For more information, see
        PutRegistryPolicy.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: InvalidParameterException; ValidationException ServerException ``error`` is ``RawError``."""
        return unwrap(
            self._with_raw_response.put_replication_configuration(x_amz_target, request_options=request_options)
        )

    def put_repository_catalog_data(
        self,
        x_amz_target: XAmzTargetPutRepositoryCatalogDataOrStr,
        *,
        request_options: RequestOptionsOrDict | None = None,
    ) -> None:
        """Creates or updates the catalog data for a repository in a public registry.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: InvalidParameterException; RepositoryNotFoundException; UnsupportedCommandException
                ServerException ``error`` is ``RawError``."""
        return unwrap(
            self._with_raw_response.put_repository_catalog_data(x_amz_target, request_options=request_options)
        )

    def start_image_scan(
        self, x_amz_target: XAmzTargetStartImageScanOrStr, *, request_options: RequestOptionsOrDict | None = None
    ) -> None:
        """Starts a basic image vulnerability scan. A basic image scan can only be started once per 24 hours on an
        individual image. This limit includes if an image was scanned on initial push. You can start up to 100,000 basic
        scans per 24 hours. This limit includes both scans on initial push and scans initiated by the StartImageScan
        API. For more information, see Basic scanning in the Amazon Elastic Container Registry User Guide.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: ImageArchivedException; ImageNotFoundException; InvalidParameterException; LimitExceededException;
                RepositoryNotFoundException; UnsupportedImageTypeException; ValidationException ServerException
                ``error`` is ``RawError``."""
        return unwrap(self._with_raw_response.start_image_scan(x_amz_target, request_options=request_options))

    def start_lifecycle_policy_preview(
        self,
        x_amz_target: XAmzTargetStartLifecyclePolicyPreviewOrStr,
        *,
        request_options: RequestOptionsOrDict | None = None,
    ) -> None:
        """Starts a preview of a lifecycle policy for the specified repository. This allows you to see the results
        before associating the lifecycle policy with the repository.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: InvalidParameterException; LifecyclePolicyNotFoundException;
                LifecyclePolicyPreviewInProgressException; RepositoryNotFoundException; ValidationException
                ServerException ``error`` is ``RawError``."""
        return unwrap(
            self._with_raw_response.start_lifecycle_policy_preview(x_amz_target, request_options=request_options)
        )

    def tag_resource(
        self, x_amz_target: XAmzTargetTagResourceOrStr, *, request_options: RequestOptionsOrDict | None = None
    ) -> None:
        """Adds specified tags to a resource with the specified ARN. Existing tags on a resource are not changed if they
        are not specified in the request parameters.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: InvalidParameterException; InvalidTagParameterException; RepositoryNotFoundException;
                TooManyTagsException ServerException ``error`` is ``RawError``."""
        return unwrap(self._with_raw_response.tag_resource(x_amz_target, request_options=request_options))

    def untag_resource(
        self, x_amz_target: XAmzTargetUntagResourceOrStr, *, request_options: RequestOptionsOrDict | None = None
    ) -> None:
        """Deletes specified tags from a resource.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: InvalidParameterException; InvalidTagParameterException; RepositoryNotFoundException;
                TooManyTagsException ServerException ``error`` is ``RawError``."""
        return unwrap(self._with_raw_response.untag_resource(x_amz_target, request_options=request_options))

    def update_image_storage_class(
        self,
        x_amz_target: XAmzTargetUpdateImageStorageClassOrStr,
        *,
        request_options: RequestOptionsOrDict | None = None,
    ) -> None:
        """Transitions an image between storage classes. You can transition images from Amazon ECR standard storage
        class to Amazon ECR archival storage class for long-term storage, or restore archived images back to Amazon ECR
        standard.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: ImageNotFoundException; ImageStorageClassUpdateNotSupportedException; InvalidParameterException;
                RepositoryNotFoundException; ValidationException ServerException ``error`` is ``RawError``."""
        return unwrap(self._with_raw_response.update_image_storage_class(x_amz_target, request_options=request_options))

    def upload_layer_part(
        self, x_amz_target: XAmzTargetUploadLayerPartOrStr, *, request_options: RequestOptionsOrDict | None = None
    ) -> None:
        """Uploads an image layer part to Amazon ECR. When an image is pushed, each new image layer is uploaded in
        parts. The maximum size of each image layer part can be 20971520 bytes (or about 20MB). The UploadLayerPart API
        is called once per each new image layer part. This operation is used by the Amazon ECR proxy and is not
        generally used by customers for pulling and pushing images. In most cases, you should use the docker CLI to
        pull, tag, and push images.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: InvalidLayerPartException; InvalidParameterException; KmsException; LimitExceededException;
                RepositoryNotFoundException; UploadNotFoundException ServerException ``error`` is ``RawError``."""
        return unwrap(self._with_raw_response.upload_layer_part(x_amz_target, request_options=request_options))

    @property
    def with_raw_response(self) -> OperationsWithRawResponse:
        return self._with_raw_response


class AsyncOperations:
    def __init__(self, client: AsyncRawClient, server: Server, auth: AsyncAuthSchemes) -> None:
        self._with_raw_response = AsyncOperationsWithRawResponse(client, server, auth)

    async def batch_check_layer_availability(
        self,
        x_amz_target: XAmzTargetBatchCheckLayerAvailabilityOrStr,
        *,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> None:
        """Checks the availability of one or more image layers in a repository. When an image is pushed to a repository,
        each image layer is checked to verify if it has been uploaded before. If it has been uploaded, then the image
        layer is skipped. This operation is used by the Amazon ECR proxy and is not generally used by customers for
        pulling and pushing images. In most cases, you should use the docker CLI to pull, tag, and push images.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: InvalidParameterException; RepositoryNotFoundException ServerException ``error`` is
                ``RawError``."""
        return unwrap(
            await self._with_raw_response.batch_check_layer_availability(x_amz_target, request_options=request_options)
        )

    async def batch_delete_image(
        self, x_amz_target: XAmzTargetBatchDeleteImageOrStr, *, request_options: AsyncRequestOptionsOrDict | None = None
    ) -> None:
        """Deletes a list of specified images within a repository. Images are specified with either an imageTag or
        imageDigest. You can remove a tag from an image by specifying the image's tag in your request. When you remove
        the last tag from an image, the image is deleted from your repository. You can completely delete an image (and
        all of its tags) by specifying the image's digest in your request.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: InvalidParameterException; RepositoryNotFoundException ServerException ``error`` is
                ``RawError``."""
        return unwrap(await self._with_raw_response.batch_delete_image(x_amz_target, request_options=request_options))

    async def batch_get_repository_scanning_configuration(
        self,
        x_amz_target: XAmzTargetBatchGetRepositoryScanningConfigurationOrStr,
        *,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> None:
        """Gets the scanning configuration for one or more repositories.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: InvalidParameterException; RepositoryNotFoundException; ValidationException ServerException
                ``error`` is ``RawError``."""
        return unwrap(
            await self._with_raw_response.batch_get_repository_scanning_configuration(
                x_amz_target, request_options=request_options
            ),
        )

    async def complete_layer_upload(
        self,
        x_amz_target: XAmzTargetAmazonElasticContainerRegistryOperationsApiOrStr,
        *,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> None:
        """Informs Amazon ECR that the image layer upload has completed for a specified registry, repository name, and
        upload ID. You can optionally provide a sha256 digest of the image layer for data validation purposes. When an
        image is pushed, the CompleteLayerUpload API is called once per each new image layer to verify that the upload
        has completed. This operation is used by the Amazon ECR proxy and is not generally used by customers for pulling
        and pushing images. In most cases, you should use the docker CLI to pull, tag, and push images.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: EmptyUploadException; InvalidLayerException; InvalidParameterException; KmsException;
                LayerAlreadyExistsException; LayerPartTooSmallException; RepositoryNotFoundException;
                UploadNotFoundException ServerException ``error`` is ``RawError``."""
        return unwrap(
            await self._with_raw_response.complete_layer_upload(x_amz_target, request_options=request_options)
        )

    async def describe_image_replication_status(
        self,
        x_amz_target: XAmzTargetDescribeImageReplicationStatusOrStr,
        *,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> None:
        """Returns the replication status for a specified image.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: ImageNotFoundException; InvalidParameterException; RepositoryNotFoundException;
                ValidationException ServerException ``error`` is ``RawError``."""
        return unwrap(
            await self._with_raw_response.describe_image_replication_status(
                x_amz_target, request_options=request_options
            ),
        )

    async def describe_image_scan_findings(
        self,
        x_amz_target: XAmzTargetDescribeImageScanFindingsOrStr,
        *,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> None:
        """Returns the scan findings for the specified image.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: ImageNotFoundException; InvalidParameterException; RepositoryNotFoundException;
                ScanNotFoundException; ValidationException ServerException ``error`` is ``RawError``."""
        return unwrap(
            await self._with_raw_response.describe_image_scan_findings(x_amz_target, request_options=request_options)
        )

    async def describe_image_signing_status(
        self,
        x_amz_target: XAmzTargetDescribeImageSigningStatusOrStr,
        *,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> None:
        """Returns the signing status for a specified image. If the image matched signing rules that reference different
        signing profiles, a status is returned for each profile. For more information, see Managed signing in the Amazon
        Elastic Container Registry User Guide.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: ImageNotFoundException; InvalidParameterException; RepositoryNotFoundException;
                ValidationException ServerException ``error`` is ``RawError``."""
        return unwrap(
            await self._with_raw_response.describe_image_signing_status(x_amz_target, request_options=request_options)
        )

    async def describe_image_tags(
        self,
        x_amz_target: XAmzTargetDescribeImageTagsOrStr,
        *,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> None:
        """Returns the image tag details for a repository in a public registry.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: InvalidParameterException; RepositoryNotFoundException; UnsupportedCommandException
                ServerException ``error`` is ``RawError``."""
        return unwrap(await self._with_raw_response.describe_image_tags(x_amz_target, request_options=request_options))

    async def describe_images(
        self, x_amz_target: XAmzTargetDescribeImagesOrStr, *, request_options: AsyncRequestOptionsOrDict | None = None
    ) -> None:
        """Returns metadata about the images in a repository. Starting with Docker version 1.9, the Docker client
        compresses image layers before pushing them to a V2 Docker registry. The output of the docker images command
        shows the uncompressed image size. Therefore, Docker might return a larger image than the image shown in the
        Amazon Web Services Management Console. The new version of Amazon ECR Basic Scanning doesn't use the
        ImageDetail$imageScanFindingsSummary and ImageDetail$imageScanStatus attributes from the API response to return
        scan results. Use the DescribeImageScanFindings API instead. For more information about Amazon Web Services
        native basic scanning, see Scan images for software vulnerabilities in Amazon ECR.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: ImageNotFoundException; InvalidParameterException; RepositoryNotFoundException ServerException
                ``error`` is ``RawError``."""
        return unwrap(await self._with_raw_response.describe_images(x_amz_target, request_options=request_options))

    async def describe_registries(
        self,
        x_amz_target: XAmzTargetDescribeRegistriesOrStr,
        *,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> None:
        """Returns details for a public registry.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: InvalidParameterException; UnsupportedCommandException ServerException ``error`` is
                ``RawError``."""
        return unwrap(await self._with_raw_response.describe_registries(x_amz_target, request_options=request_options))

    async def describe_registry(
        self, x_amz_target: XAmzTargetDescribeRegistryOrStr, *, request_options: AsyncRequestOptionsOrDict | None = None
    ) -> None:
        """Describes the settings for a registry. The replication configuration for a repository can be created or
        updated with the PutReplicationConfiguration API action.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: InvalidParameterException; ValidationException ServerException ``error`` is ``RawError``."""
        return unwrap(await self._with_raw_response.describe_registry(x_amz_target, request_options=request_options))

    async def describe_replication_backfill_results(
        self,
        x_amz_target: XAmzTargetDescribeReplicationBackfillResultsOrStr,
        *,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> None:
        """Returns the status, progress, and per-image results for a replication backfill. The backfill to describe is
        identified by the replicationBackfillId returned by the StartReplicationBackfill operation. The per-image
        results are available only after the replication backfill reaches a terminal status.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: InvalidParameterException; ReplicationBackfillNotFoundException; ValidationException
                ServerException ``error`` is ``RawError``."""
        return unwrap(
            await self._with_raw_response.describe_replication_backfill_results(
                x_amz_target, request_options=request_options
            ),
        )

    async def get_account_setting(
        self,
        x_amz_target: XAmzTargetGetAccountSettingOrStr,
        *,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> None:
        """Retrieves the account setting value for the specified setting name.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: InvalidParameterException; ValidationException ServerException ``error`` is ``RawError``."""
        return unwrap(await self._with_raw_response.get_account_setting(x_amz_target, request_options=request_options))

    async def get_authorization_token(
        self,
        x_amz_target: XAmzTargetGetAuthorizationTokenOrStr,
        *,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> None:
        """Retrieves an authorization token. An authorization token represents your IAM authentication credentials and
        can be used to access any Amazon ECR registry that your IAM principal has access to. The authorization token is
        valid for 12 hours. The authorizationToken returned is a base64 encoded string that can be decoded and used in a
        docker login command to authenticate to a registry. The CLI offers an get-login-password command that simplifies
        the login process. For more information, see Registry authentication in the Amazon Elastic Container Registry
        User Guide.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: InvalidParameterException ServerException ``error`` is ``RawError``."""
        return unwrap(
            await self._with_raw_response.get_authorization_token(x_amz_target, request_options=request_options)
        )

    async def get_download_url_for_layer(
        self,
        x_amz_target: XAmzTargetGetDownloadUrlForLayerOrStr,
        *,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> None:
        """Retrieves the pre-signed Amazon S3 download URL corresponding to an image layer. You can only get URLs for
        image layers that are referenced in an image. When an image is pulled, the GetDownloadUrlForLayer API is called
        once per image layer that is not already cached. This operation is used by the Amazon ECR proxy and is not
        generally used by customers for pulling and pushing images. In most cases, you should use the docker CLI to
        pull, tag, and push images.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: InvalidParameterException; LayerInaccessibleException; LayersNotFoundException;
                RepositoryNotFoundException; UnableToGetUpstreamLayerException ServerException ``error`` is
                ``RawError``."""
        return unwrap(
            await self._with_raw_response.get_download_url_for_layer(x_amz_target, request_options=request_options)
        )

    async def get_lifecycle_policy_preview(
        self,
        x_amz_target: XAmzTargetGetLifecyclePolicyPreviewOrStr,
        *,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> None:
        """Retrieves the results of the lifecycle policy preview request for the specified repository.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: InvalidParameterException; LifecyclePolicyPreviewNotFoundException; RepositoryNotFoundException;
                ValidationException ServerException ``error`` is ``RawError``."""
        return unwrap(
            await self._with_raw_response.get_lifecycle_policy_preview(x_amz_target, request_options=request_options)
        )

    async def get_registry_catalog_data(
        self,
        x_amz_target: XAmzTargetGetRegistryCatalogDataOrStr,
        *,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> None:
        """Retrieves catalog metadata for a public registry.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: ServerException UnsupportedCommandException ``error`` is ``RawError``."""
        return unwrap(
            await self._with_raw_response.get_registry_catalog_data(x_amz_target, request_options=request_options)
        )

    async def get_registry_scanning_configuration(
        self,
        x_amz_target: XAmzTargetGetRegistryScanningConfigurationOrStr,
        *,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> None:
        """Retrieves the scanning configuration for a registry.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: InvalidParameterException; ValidationException ServerException ``error`` is ``RawError``."""
        return unwrap(
            await self._with_raw_response.get_registry_scanning_configuration(
                x_amz_target, request_options=request_options
            ),
        )

    async def get_repository_catalog_data(
        self,
        x_amz_target: XAmzTargetGetRepositoryCatalogDataOrStr,
        *,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> None:
        """Retrieve catalog metadata for a repository in a public registry. This metadata is displayed publicly in the
        Amazon ECR Public Gallery.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: InvalidParameterException; RepositoryCatalogDataNotFoundException; RepositoryNotFoundException;
                UnsupportedCommandException ServerException ``error`` is ``RawError``."""
        return unwrap(
            await self._with_raw_response.get_repository_catalog_data(x_amz_target, request_options=request_options)
        )

    async def initiate_layer_upload(
        self,
        x_amz_target: XAmzTargetInitiateLayerUploadOrStr,
        *,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> None:
        """Notifies Amazon ECR that you intend to upload an image layer. When an image is pushed, the
        InitiateLayerUpload API is called once per image layer that has not already been uploaded. Whether or not an
        image layer has been uploaded is determined by the BatchCheckLayerAvailability API action. This operation is
        used by the Amazon ECR proxy and is not generally used by customers for pulling and pushing images. In most
        cases, you should use the docker CLI to pull, tag, and push images.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: InvalidParameterException; KmsException; RepositoryNotFoundException ServerException ``error`` is
                ``RawError``."""
        return unwrap(
            await self._with_raw_response.initiate_layer_upload(x_amz_target, request_options=request_options)
        )

    async def list_image_referrers(
        self,
        x_amz_target: XAmzTargetListImageReferrersOrStr,
        *,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> None:
        """Lists the artifacts associated with a specified subject image. The IAM principal invoking this operation must
        have the ecr:BatchGetImage permission.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: InvalidParameterException; RepositoryNotFoundException;
                UnableToListUpstreamImageReferrersException; ValidationException ServerException ``error`` is
                ``RawError``."""
        return unwrap(await self._with_raw_response.list_image_referrers(x_amz_target, request_options=request_options))

    async def list_tags_for_resource(
        self,
        x_amz_target: XAmzTargetListTagsForResourceOrStr,
        *,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> None:
        """List the tags for an Amazon ECR resource.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: InvalidParameterException; RepositoryNotFoundException ServerException ``error`` is
                ``RawError``."""
        return unwrap(
            await self._with_raw_response.list_tags_for_resource(x_amz_target, request_options=request_options)
        )

    async def put_account_setting(
        self,
        x_amz_target: XAmzTargetPutAccountSettingOrStr,
        *,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> None:
        """Allows you to change the basic scan type version or registry policy scope.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: InvalidParameterException; LimitExceededException; ValidationException ServerException ``error``
                is ``RawError``."""
        return unwrap(await self._with_raw_response.put_account_setting(x_amz_target, request_options=request_options))

    async def put_image_scanning_configuration(
        self,
        x_amz_target: XAmzTargetPutImageScanningConfigurationOrStr,
        *,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> None:
        """The PutImageScanningConfiguration API is being deprecated, in favor of specifying the image scanning
        configuration at the registry level. For more information, see PutRegistryScanningConfiguration. Updates the
        image scanning configuration for the specified repository.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: InvalidParameterException; RepositoryNotFoundException; ValidationException ServerException
                ``error`` is ``RawError``."""
        return unwrap(
            await self._with_raw_response.put_image_scanning_configuration(
                x_amz_target, request_options=request_options
            ),
        )

    async def put_image_tag_mutability(
        self,
        x_amz_target: XAmzTargetPutImageTagMutabilityOrStr,
        *,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> None:
        """Updates the image tag mutability settings for the specified repository. For more information, see Image tag
        mutability in the Amazon Elastic Container Registry User Guide.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: InvalidParameterException; RepositoryNotFoundException ServerException ``error`` is
                ``RawError``."""
        return unwrap(
            await self._with_raw_response.put_image_tag_mutability(x_amz_target, request_options=request_options)
        )

    async def put_registry_catalog_data(
        self,
        x_amz_target: XAmzTargetPutRegistryCatalogDataOrStr,
        *,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> None:
        """Create or update the catalog data for a public registry.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: InvalidParameterException; UnsupportedCommandException ServerException ``error`` is
                ``RawError``."""
        return unwrap(
            await self._with_raw_response.put_registry_catalog_data(x_amz_target, request_options=request_options)
        )

    async def put_registry_scanning_configuration(
        self,
        x_amz_target: XAmzTargetPutRegistryScanningConfigurationOrStr,
        *,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> None:
        """Creates or updates the scanning configuration for your private registry.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: BlockedByOrganizationPolicyException; InvalidParameterException; ValidationException
                ServerException ``error`` is ``RawError``."""
        return unwrap(
            await self._with_raw_response.put_registry_scanning_configuration(
                x_amz_target, request_options=request_options
            ),
        )

    async def put_replication_configuration(
        self,
        x_amz_target: XAmzTargetPutReplicationConfigurationOrStr,
        *,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> None:
        """Creates or updates the replication configuration for a registry. The existing replication configuration for a
        repository can be retrieved with the DescribeRegistry API action. The first time the PutReplicationConfiguration
        API is called, a service-linked IAM role is created in your account for the replication process. For more
        information, see Using service-linked roles for Amazon ECR in the Amazon Elastic Container Registry User Guide.
        For more information on the custom role for replication, see Creating an IAM role for replication. When
        configuring cross-account replication, the destination account must grant the source account permission to
        replicate. This permission is controlled using a registry permissions policy. For more information, see
        PutRegistryPolicy.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: InvalidParameterException; ValidationException ServerException ``error`` is ``RawError``."""
        return unwrap(
            await self._with_raw_response.put_replication_configuration(x_amz_target, request_options=request_options)
        )

    async def put_repository_catalog_data(
        self,
        x_amz_target: XAmzTargetPutRepositoryCatalogDataOrStr,
        *,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> None:
        """Creates or updates the catalog data for a repository in a public registry.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: InvalidParameterException; RepositoryNotFoundException; UnsupportedCommandException
                ServerException ``error`` is ``RawError``."""
        return unwrap(
            await self._with_raw_response.put_repository_catalog_data(x_amz_target, request_options=request_options)
        )

    async def start_image_scan(
        self, x_amz_target: XAmzTargetStartImageScanOrStr, *, request_options: AsyncRequestOptionsOrDict | None = None
    ) -> None:
        """Starts a basic image vulnerability scan. A basic image scan can only be started once per 24 hours on an
        individual image. This limit includes if an image was scanned on initial push. You can start up to 100,000 basic
        scans per 24 hours. This limit includes both scans on initial push and scans initiated by the StartImageScan
        API. For more information, see Basic scanning in the Amazon Elastic Container Registry User Guide.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: ImageArchivedException; ImageNotFoundException; InvalidParameterException; LimitExceededException;
                RepositoryNotFoundException; UnsupportedImageTypeException; ValidationException ServerException
                ``error`` is ``RawError``."""
        return unwrap(await self._with_raw_response.start_image_scan(x_amz_target, request_options=request_options))

    async def start_lifecycle_policy_preview(
        self,
        x_amz_target: XAmzTargetStartLifecyclePolicyPreviewOrStr,
        *,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> None:
        """Starts a preview of a lifecycle policy for the specified repository. This allows you to see the results
        before associating the lifecycle policy with the repository.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: InvalidParameterException; LifecyclePolicyNotFoundException;
                LifecyclePolicyPreviewInProgressException; RepositoryNotFoundException; ValidationException
                ServerException ``error`` is ``RawError``."""
        return unwrap(
            await self._with_raw_response.start_lifecycle_policy_preview(x_amz_target, request_options=request_options)
        )

    async def tag_resource(
        self, x_amz_target: XAmzTargetTagResourceOrStr, *, request_options: AsyncRequestOptionsOrDict | None = None
    ) -> None:
        """Adds specified tags to a resource with the specified ARN. Existing tags on a resource are not changed if they
        are not specified in the request parameters.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: InvalidParameterException; InvalidTagParameterException; RepositoryNotFoundException;
                TooManyTagsException ServerException ``error`` is ``RawError``."""
        return unwrap(await self._with_raw_response.tag_resource(x_amz_target, request_options=request_options))

    async def untag_resource(
        self, x_amz_target: XAmzTargetUntagResourceOrStr, *, request_options: AsyncRequestOptionsOrDict | None = None
    ) -> None:
        """Deletes specified tags from a resource.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: InvalidParameterException; InvalidTagParameterException; RepositoryNotFoundException;
                TooManyTagsException ServerException ``error`` is ``RawError``."""
        return unwrap(await self._with_raw_response.untag_resource(x_amz_target, request_options=request_options))

    async def update_image_storage_class(
        self,
        x_amz_target: XAmzTargetUpdateImageStorageClassOrStr,
        *,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> None:
        """Transitions an image between storage classes. You can transition images from Amazon ECR standard storage
        class to Amazon ECR archival storage class for long-term storage, or restore archived images back to Amazon ECR
        standard.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: ImageNotFoundException; ImageStorageClassUpdateNotSupportedException; InvalidParameterException;
                RepositoryNotFoundException; ValidationException ServerException ``error`` is ``RawError``."""
        return unwrap(
            await self._with_raw_response.update_image_storage_class(x_amz_target, request_options=request_options)
        )

    async def upload_layer_part(
        self, x_amz_target: XAmzTargetUploadLayerPartOrStr, *, request_options: AsyncRequestOptionsOrDict | None = None
    ) -> None:
        """Uploads an image layer part to Amazon ECR. When an image is pushed, each new image layer is uploaded in
        parts. The maximum size of each image layer part can be 20971520 bytes (or about 20MB). The UploadLayerPart API
        is called once per each new image layer part. This operation is used by the Amazon ECR proxy and is not
        generally used by customers for pulling and pushing images. In most cases, you should use the docker CLI to
        pull, tag, and push images.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: InvalidLayerPartException; InvalidParameterException; KmsException; LimitExceededException;
                RepositoryNotFoundException; UploadNotFoundException ServerException ``error`` is ``RawError``."""
        return unwrap(await self._with_raw_response.upload_layer_part(x_amz_target, request_options=request_options))

    @property
    def with_raw_response(self) -> AsyncOperationsWithRawResponse:
        return self._with_raw_response


class OperationsWithRawResponse(SecuredRawResponse[RawClient, Server, AuthSchemes]):
    def batch_check_layer_availability(
        self,
        x_amz_target: XAmzTargetBatchCheckLayerAvailabilityOrStr,
        *,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ApiResult[None, BatchCheckLayerAvailabilityErrorBody]:
        """Checks the availability of one or more image layers in a repository. When an image is pushed to a repository,
        each image layer is checked to verify if it has been uploaded before. If it has been uploaded, then the image
        layer is skipped. This operation is used by the Amazon ECR proxy and is not generally used by customers for
        pulling and pushing images. In most cases, you should use the docker CLI to pull, tag, and push images.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="POST",
            url_template=self._server.default("/#BatchCheckLayerAvailability"),
            headers=[
                param[XAmzTargetBatchCheckLayerAvailabilityOrStr]("X-Amz-Target", x_amz_target),
                param[UUID]("Idempotency-Key", uuid4()),
            ],
            auth_scheme=self._auth.sigv4,
            decoder=empty_response,
            error_mapper=batch_check_layer_availability_error_mapper,
            request_options=request_options,
        )

    def batch_delete_image(
        self, x_amz_target: XAmzTargetBatchDeleteImageOrStr, *, request_options: RequestOptionsOrDict | None = None
    ) -> ApiResult[None, BatchDeleteImageErrorBody]:
        """Deletes a list of specified images within a repository. Images are specified with either an imageTag or
        imageDigest. You can remove a tag from an image by specifying the image's tag in your request. When you remove
        the last tag from an image, the image is deleted from your repository. You can completely delete an image (and
        all of its tags) by specifying the image's digest in your request.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="POST",
            url_template=self._server.default("/#BatchDeleteImage"),
            headers=[
                param[XAmzTargetBatchDeleteImageOrStr]("X-Amz-Target", x_amz_target),
                param[UUID]("Idempotency-Key", uuid4()),
            ],
            auth_scheme=self._auth.sigv4,
            decoder=empty_response,
            error_mapper=batch_delete_image_error_mapper,
            request_options=request_options,
        )

    def batch_get_repository_scanning_configuration(
        self,
        x_amz_target: XAmzTargetBatchGetRepositoryScanningConfigurationOrStr,
        *,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ApiResult[None, BatchGetRepositoryScanningConfigurationErrorBody]:
        """Gets the scanning configuration for one or more repositories.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="POST",
            url_template=self._server.default("/#BatchGetRepositoryScanningConfiguration"),
            headers=[
                param[XAmzTargetBatchGetRepositoryScanningConfigurationOrStr]("X-Amz-Target", x_amz_target),
                param[UUID]("Idempotency-Key", uuid4()),
            ],
            auth_scheme=self._auth.sigv4,
            decoder=empty_response,
            error_mapper=batch_get_repository_scanning_configuration_error_mapper,
            request_options=request_options,
        )

    def complete_layer_upload(
        self,
        x_amz_target: XAmzTargetAmazonElasticContainerRegistryOperationsApiOrStr,
        *,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ApiResult[None, CompleteLayerUploadErrorBody]:
        """Informs Amazon ECR that the image layer upload has completed for a specified registry, repository name, and
        upload ID. You can optionally provide a sha256 digest of the image layer for data validation purposes. When an
        image is pushed, the CompleteLayerUpload API is called once per each new image layer to verify that the upload
        has completed. This operation is used by the Amazon ECR proxy and is not generally used by customers for pulling
        and pushing images. In most cases, you should use the docker CLI to pull, tag, and push images.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="POST",
            url_template=self._server.default("/#CompleteLayerUpload"),
            headers=[
                param[XAmzTargetAmazonElasticContainerRegistryOperationsApiOrStr]("X-Amz-Target", x_amz_target),
                param[UUID]("Idempotency-Key", uuid4()),
            ],
            auth_scheme=self._auth.sigv4,
            decoder=empty_response,
            error_mapper=complete_layer_upload_error_mapper,
            request_options=request_options,
        )

    def describe_image_replication_status(
        self,
        x_amz_target: XAmzTargetDescribeImageReplicationStatusOrStr,
        *,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ApiResult[None, DescribeImageReplicationStatusErrorBody]:
        """Returns the replication status for a specified image.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="POST",
            url_template=self._server.default("/#DescribeImageReplicationStatus"),
            headers=[
                param[XAmzTargetDescribeImageReplicationStatusOrStr]("X-Amz-Target", x_amz_target),
                param[UUID]("Idempotency-Key", uuid4()),
            ],
            auth_scheme=self._auth.sigv4,
            decoder=empty_response,
            error_mapper=describe_image_replication_status_error_mapper,
            request_options=request_options,
        )

    def describe_image_scan_findings(
        self,
        x_amz_target: XAmzTargetDescribeImageScanFindingsOrStr,
        *,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ApiResult[None, DescribeImageScanFindingsErrorBody]:
        """Returns the scan findings for the specified image.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="POST",
            url_template=self._server.default("/#DescribeImageScanFindings"),
            headers=[
                param[XAmzTargetDescribeImageScanFindingsOrStr]("X-Amz-Target", x_amz_target),
                param[UUID]("Idempotency-Key", uuid4()),
            ],
            auth_scheme=self._auth.sigv4,
            decoder=empty_response,
            error_mapper=describe_image_scan_findings_error_mapper,
            request_options=request_options,
        )

    def describe_image_signing_status(
        self,
        x_amz_target: XAmzTargetDescribeImageSigningStatusOrStr,
        *,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ApiResult[None, DescribeImageSigningStatusErrorBody]:
        """Returns the signing status for a specified image. If the image matched signing rules that reference different
        signing profiles, a status is returned for each profile. For more information, see Managed signing in the Amazon
        Elastic Container Registry User Guide.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="POST",
            url_template=self._server.default("/#DescribeImageSigningStatus"),
            headers=[
                param[XAmzTargetDescribeImageSigningStatusOrStr]("X-Amz-Target", x_amz_target),
                param[UUID]("Idempotency-Key", uuid4()),
            ],
            auth_scheme=self._auth.sigv4,
            decoder=empty_response,
            error_mapper=describe_image_signing_status_error_mapper,
            request_options=request_options,
        )

    def describe_image_tags(
        self, x_amz_target: XAmzTargetDescribeImageTagsOrStr, *, request_options: RequestOptionsOrDict | None = None
    ) -> ApiResult[None, DescribeImageTagsErrorBody]:
        """Returns the image tag details for a repository in a public registry.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="POST",
            url_template=self._server.secondary("/#DescribeImageTags"),
            headers=[
                param[XAmzTargetDescribeImageTagsOrStr]("X-Amz-Target", x_amz_target),
                param[UUID]("Idempotency-Key", uuid4()),
            ],
            auth_scheme=self._auth.sigv4,
            decoder=empty_response,
            error_mapper=describe_image_tags_error_mapper,
            request_options=request_options,
        )

    def describe_images(
        self, x_amz_target: XAmzTargetDescribeImagesOrStr, *, request_options: RequestOptionsOrDict | None = None
    ) -> ApiResult[None, DescribeImagesErrorBody]:
        """Returns metadata about the images in a repository. Starting with Docker version 1.9, the Docker client
        compresses image layers before pushing them to a V2 Docker registry. The output of the docker images command
        shows the uncompressed image size. Therefore, Docker might return a larger image than the image shown in the
        Amazon Web Services Management Console. The new version of Amazon ECR Basic Scanning doesn't use the
        ImageDetail$imageScanFindingsSummary and ImageDetail$imageScanStatus attributes from the API response to return
        scan results. Use the DescribeImageScanFindings API instead. For more information about Amazon Web Services
        native basic scanning, see Scan images for software vulnerabilities in Amazon ECR.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="POST",
            url_template=self._server.default("/#DescribeImages"),
            headers=[
                param[XAmzTargetDescribeImagesOrStr]("X-Amz-Target", x_amz_target),
                param[UUID]("Idempotency-Key", uuid4()),
            ],
            auth_scheme=self._auth.sigv4,
            decoder=empty_response,
            error_mapper=describe_images_error_mapper,
            request_options=request_options,
        )

    def describe_registries(
        self, x_amz_target: XAmzTargetDescribeRegistriesOrStr, *, request_options: RequestOptionsOrDict | None = None
    ) -> ApiResult[None, DescribeRegistriesErrorBody]:
        """Returns details for a public registry.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="POST",
            url_template=self._server.secondary("/#DescribeRegistries"),
            headers=[
                param[XAmzTargetDescribeRegistriesOrStr]("X-Amz-Target", x_amz_target),
                param[UUID]("Idempotency-Key", uuid4()),
            ],
            auth_scheme=self._auth.sigv4,
            decoder=empty_response,
            error_mapper=describe_registries_error_mapper,
            request_options=request_options,
        )

    def describe_registry(
        self, x_amz_target: XAmzTargetDescribeRegistryOrStr, *, request_options: RequestOptionsOrDict | None = None
    ) -> ApiResult[None, DescribeRegistryErrorBody]:
        """Describes the settings for a registry. The replication configuration for a repository can be created or
        updated with the PutReplicationConfiguration API action.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="POST",
            url_template=self._server.default("/#DescribeRegistry"),
            headers=[
                param[XAmzTargetDescribeRegistryOrStr]("X-Amz-Target", x_amz_target),
                param[UUID]("Idempotency-Key", uuid4()),
            ],
            auth_scheme=self._auth.sigv4,
            decoder=empty_response,
            error_mapper=describe_registry_error_mapper,
            request_options=request_options,
        )

    def describe_replication_backfill_results(
        self,
        x_amz_target: XAmzTargetDescribeReplicationBackfillResultsOrStr,
        *,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ApiResult[None, DescribeReplicationBackfillResultsErrorBody]:
        """Returns the status, progress, and per-image results for a replication backfill. The backfill to describe is
        identified by the replicationBackfillId returned by the StartReplicationBackfill operation. The per-image
        results are available only after the replication backfill reaches a terminal status.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="POST",
            url_template=self._server.default("/#DescribeReplicationBackfillResults"),
            headers=[
                param[XAmzTargetDescribeReplicationBackfillResultsOrStr]("X-Amz-Target", x_amz_target),
                param[UUID]("Idempotency-Key", uuid4()),
            ],
            auth_scheme=self._auth.sigv4,
            decoder=empty_response,
            error_mapper=describe_replication_backfill_results_error_mapper,
            request_options=request_options,
        )

    def get_account_setting(
        self, x_amz_target: XAmzTargetGetAccountSettingOrStr, *, request_options: RequestOptionsOrDict | None = None
    ) -> ApiResult[None, GetAccountSettingErrorBody]:
        """Retrieves the account setting value for the specified setting name.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="POST",
            url_template=self._server.default("/#GetAccountSetting"),
            headers=[
                param[XAmzTargetGetAccountSettingOrStr]("X-Amz-Target", x_amz_target),
                param[UUID]("Idempotency-Key", uuid4()),
            ],
            auth_scheme=self._auth.sigv4,
            decoder=empty_response,
            error_mapper=get_account_setting_error_mapper,
            request_options=request_options,
        )

    def get_authorization_token(
        self, x_amz_target: XAmzTargetGetAuthorizationTokenOrStr, *, request_options: RequestOptionsOrDict | None = None
    ) -> ApiResult[None, GetAuthorizationTokenErrorBody]:
        """Retrieves an authorization token. An authorization token represents your IAM authentication credentials and
        can be used to access any Amazon ECR registry that your IAM principal has access to. The authorization token is
        valid for 12 hours. The authorizationToken returned is a base64 encoded string that can be decoded and used in a
        docker login command to authenticate to a registry. The CLI offers an get-login-password command that simplifies
        the login process. For more information, see Registry authentication in the Amazon Elastic Container Registry
        User Guide.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="POST",
            url_template=self._server.default("/#GetAuthorizationToken"),
            headers=[
                param[XAmzTargetGetAuthorizationTokenOrStr]("X-Amz-Target", x_amz_target),
                param[UUID]("Idempotency-Key", uuid4()),
            ],
            auth_scheme=self._auth.sigv4,
            decoder=empty_response,
            error_mapper=get_authorization_token_error_mapper,
            request_options=request_options,
        )

    def get_download_url_for_layer(
        self,
        x_amz_target: XAmzTargetGetDownloadUrlForLayerOrStr,
        *,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ApiResult[None, GetDownloadUrlForLayerErrorBody]:
        """Retrieves the pre-signed Amazon S3 download URL corresponding to an image layer. You can only get URLs for
        image layers that are referenced in an image. When an image is pulled, the GetDownloadUrlForLayer API is called
        once per image layer that is not already cached. This operation is used by the Amazon ECR proxy and is not
        generally used by customers for pulling and pushing images. In most cases, you should use the docker CLI to
        pull, tag, and push images.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="POST",
            url_template=self._server.default("/#GetDownloadUrlForLayer"),
            headers=[
                param[XAmzTargetGetDownloadUrlForLayerOrStr]("X-Amz-Target", x_amz_target),
                param[UUID]("Idempotency-Key", uuid4()),
            ],
            auth_scheme=self._auth.sigv4,
            decoder=empty_response,
            error_mapper=get_download_url_for_layer_error_mapper,
            request_options=request_options,
        )

    def get_lifecycle_policy_preview(
        self,
        x_amz_target: XAmzTargetGetLifecyclePolicyPreviewOrStr,
        *,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ApiResult[None, GetLifecyclePolicyPreviewErrorBody]:
        """Retrieves the results of the lifecycle policy preview request for the specified repository.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="POST",
            url_template=self._server.default("/#GetLifecyclePolicyPreview"),
            headers=[
                param[XAmzTargetGetLifecyclePolicyPreviewOrStr]("X-Amz-Target", x_amz_target),
                param[UUID]("Idempotency-Key", uuid4()),
            ],
            auth_scheme=self._auth.sigv4,
            decoder=empty_response,
            error_mapper=get_lifecycle_policy_preview_error_mapper,
            request_options=request_options,
        )

    def get_registry_catalog_data(
        self,
        x_amz_target: XAmzTargetGetRegistryCatalogDataOrStr,
        *,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ApiResult[None, GetRegistryCatalogDataErrorBody]:
        """Retrieves catalog metadata for a public registry.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="POST",
            url_template=self._server.secondary("/#GetRegistryCatalogData"),
            headers=[
                param[XAmzTargetGetRegistryCatalogDataOrStr]("X-Amz-Target", x_amz_target),
                param[UUID]("Idempotency-Key", uuid4()),
            ],
            auth_scheme=self._auth.sigv4,
            decoder=empty_response,
            error_mapper=get_registry_catalog_data_error_mapper,
            request_options=request_options,
        )

    def get_registry_scanning_configuration(
        self,
        x_amz_target: XAmzTargetGetRegistryScanningConfigurationOrStr,
        *,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ApiResult[None, GetRegistryScanningConfigurationErrorBody]:
        """Retrieves the scanning configuration for a registry.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="POST",
            url_template=self._server.default("/#GetRegistryScanningConfiguration"),
            headers=[
                param[XAmzTargetGetRegistryScanningConfigurationOrStr]("X-Amz-Target", x_amz_target),
                param[UUID]("Idempotency-Key", uuid4()),
            ],
            auth_scheme=self._auth.sigv4,
            decoder=empty_response,
            error_mapper=get_registry_scanning_configuration_error_mapper,
            request_options=request_options,
        )

    def get_repository_catalog_data(
        self,
        x_amz_target: XAmzTargetGetRepositoryCatalogDataOrStr,
        *,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ApiResult[None, GetRepositoryCatalogDataErrorBody]:
        """Retrieve catalog metadata for a repository in a public registry. This metadata is displayed publicly in the
        Amazon ECR Public Gallery.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="POST",
            url_template=self._server.secondary("/#GetRepositoryCatalogData"),
            headers=[
                param[XAmzTargetGetRepositoryCatalogDataOrStr]("X-Amz-Target", x_amz_target),
                param[UUID]("Idempotency-Key", uuid4()),
            ],
            auth_scheme=self._auth.sigv4,
            decoder=empty_response,
            error_mapper=get_repository_catalog_data_error_mapper,
            request_options=request_options,
        )

    def initiate_layer_upload(
        self, x_amz_target: XAmzTargetInitiateLayerUploadOrStr, *, request_options: RequestOptionsOrDict | None = None
    ) -> ApiResult[None, InitiateLayerUploadErrorBody]:
        """Notifies Amazon ECR that you intend to upload an image layer. When an image is pushed, the
        InitiateLayerUpload API is called once per image layer that has not already been uploaded. Whether or not an
        image layer has been uploaded is determined by the BatchCheckLayerAvailability API action. This operation is
        used by the Amazon ECR proxy and is not generally used by customers for pulling and pushing images. In most
        cases, you should use the docker CLI to pull, tag, and push images.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="POST",
            url_template=self._server.default("/#InitiateLayerUpload"),
            headers=[
                param[XAmzTargetInitiateLayerUploadOrStr]("X-Amz-Target", x_amz_target),
                param[UUID]("Idempotency-Key", uuid4()),
            ],
            auth_scheme=self._auth.sigv4,
            decoder=empty_response,
            error_mapper=initiate_layer_upload_error_mapper,
            request_options=request_options,
        )

    def list_image_referrers(
        self, x_amz_target: XAmzTargetListImageReferrersOrStr, *, request_options: RequestOptionsOrDict | None = None
    ) -> ApiResult[None, ListImageReferrersErrorBody]:
        """Lists the artifacts associated with a specified subject image. The IAM principal invoking this operation must
        have the ecr:BatchGetImage permission.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="POST",
            url_template=self._server.default("/#ListImageReferrers"),
            headers=[
                param[XAmzTargetListImageReferrersOrStr]("X-Amz-Target", x_amz_target),
                param[UUID]("Idempotency-Key", uuid4()),
            ],
            auth_scheme=self._auth.sigv4,
            decoder=empty_response,
            error_mapper=list_image_referrers_error_mapper,
            request_options=request_options,
        )

    def list_tags_for_resource(
        self, x_amz_target: XAmzTargetListTagsForResourceOrStr, *, request_options: RequestOptionsOrDict | None = None
    ) -> ApiResult[None, ListTagsForResourceErrorBody]:
        """List the tags for an Amazon ECR resource.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="POST",
            url_template=self._server.default("/#ListTagsForResource"),
            headers=[
                param[XAmzTargetListTagsForResourceOrStr]("X-Amz-Target", x_amz_target),
                param[UUID]("Idempotency-Key", uuid4()),
            ],
            auth_scheme=self._auth.sigv4,
            decoder=empty_response,
            error_mapper=list_tags_for_resource_error_mapper,
            request_options=request_options,
        )

    def put_account_setting(
        self, x_amz_target: XAmzTargetPutAccountSettingOrStr, *, request_options: RequestOptionsOrDict | None = None
    ) -> ApiResult[None, PutAccountSettingErrorBody]:
        """Allows you to change the basic scan type version or registry policy scope.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="POST",
            url_template=self._server.default("/#PutAccountSetting"),
            headers=[
                param[XAmzTargetPutAccountSettingOrStr]("X-Amz-Target", x_amz_target),
                param[UUID]("Idempotency-Key", uuid4()),
            ],
            auth_scheme=self._auth.sigv4,
            decoder=empty_response,
            error_mapper=put_account_setting_error_mapper,
            request_options=request_options,
        )

    def put_image_scanning_configuration(
        self,
        x_amz_target: XAmzTargetPutImageScanningConfigurationOrStr,
        *,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ApiResult[None, PutImageScanningConfigurationErrorBody]:
        """The PutImageScanningConfiguration API is being deprecated, in favor of specifying the image scanning
        configuration at the registry level. For more information, see PutRegistryScanningConfiguration. Updates the
        image scanning configuration for the specified repository.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="POST",
            url_template=self._server.default("/#PutImageScanningConfiguration"),
            headers=[
                param[XAmzTargetPutImageScanningConfigurationOrStr]("X-Amz-Target", x_amz_target),
                param[UUID]("Idempotency-Key", uuid4()),
            ],
            auth_scheme=self._auth.sigv4,
            decoder=empty_response,
            error_mapper=put_image_scanning_configuration_error_mapper,
            request_options=request_options,
        )

    def put_image_tag_mutability(
        self, x_amz_target: XAmzTargetPutImageTagMutabilityOrStr, *, request_options: RequestOptionsOrDict | None = None
    ) -> ApiResult[None, PutImageTagMutabilityErrorBody]:
        """Updates the image tag mutability settings for the specified repository. For more information, see Image tag
        mutability in the Amazon Elastic Container Registry User Guide.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="POST",
            url_template=self._server.default("/#PutImageTagMutability"),
            headers=[
                param[XAmzTargetPutImageTagMutabilityOrStr]("X-Amz-Target", x_amz_target),
                param[UUID]("Idempotency-Key", uuid4()),
            ],
            auth_scheme=self._auth.sigv4,
            decoder=empty_response,
            error_mapper=put_image_tag_mutability_error_mapper,
            request_options=request_options,
        )

    def put_registry_catalog_data(
        self,
        x_amz_target: XAmzTargetPutRegistryCatalogDataOrStr,
        *,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ApiResult[None, PutRegistryCatalogDataErrorBody]:
        """Create or update the catalog data for a public registry.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="POST",
            url_template=self._server.secondary("/#PutRegistryCatalogData"),
            headers=[
                param[XAmzTargetPutRegistryCatalogDataOrStr]("X-Amz-Target", x_amz_target),
                param[UUID]("Idempotency-Key", uuid4()),
            ],
            auth_scheme=self._auth.sigv4,
            decoder=empty_response,
            error_mapper=put_registry_catalog_data_error_mapper,
            request_options=request_options,
        )

    def put_registry_scanning_configuration(
        self,
        x_amz_target: XAmzTargetPutRegistryScanningConfigurationOrStr,
        *,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ApiResult[None, PutRegistryScanningConfigurationErrorBody]:
        """Creates or updates the scanning configuration for your private registry.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="POST",
            url_template=self._server.default("/#PutRegistryScanningConfiguration"),
            headers=[
                param[XAmzTargetPutRegistryScanningConfigurationOrStr]("X-Amz-Target", x_amz_target),
                param[UUID]("Idempotency-Key", uuid4()),
            ],
            auth_scheme=self._auth.sigv4,
            decoder=empty_response,
            error_mapper=put_registry_scanning_configuration_error_mapper,
            request_options=request_options,
        )

    def put_replication_configuration(
        self,
        x_amz_target: XAmzTargetPutReplicationConfigurationOrStr,
        *,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ApiResult[None, PutReplicationConfigurationErrorBody]:
        """Creates or updates the replication configuration for a registry. The existing replication configuration for a
        repository can be retrieved with the DescribeRegistry API action. The first time the PutReplicationConfiguration
        API is called, a service-linked IAM role is created in your account for the replication process. For more
        information, see Using service-linked roles for Amazon ECR in the Amazon Elastic Container Registry User Guide.
        For more information on the custom role for replication, see Creating an IAM role for replication. When
        configuring cross-account replication, the destination account must grant the source account permission to
        replicate. This permission is controlled using a registry permissions policy. For more information, see
        PutRegistryPolicy.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="POST",
            url_template=self._server.default("/#PutReplicationConfiguration"),
            headers=[
                param[XAmzTargetPutReplicationConfigurationOrStr]("X-Amz-Target", x_amz_target),
                param[UUID]("Idempotency-Key", uuid4()),
            ],
            auth_scheme=self._auth.sigv4,
            decoder=empty_response,
            error_mapper=put_replication_configuration_error_mapper,
            request_options=request_options,
        )

    def put_repository_catalog_data(
        self,
        x_amz_target: XAmzTargetPutRepositoryCatalogDataOrStr,
        *,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ApiResult[None, PutRepositoryCatalogDataErrorBody]:
        """Creates or updates the catalog data for a repository in a public registry.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="POST",
            url_template=self._server.secondary("/#PutRepositoryCatalogData"),
            headers=[
                param[XAmzTargetPutRepositoryCatalogDataOrStr]("X-Amz-Target", x_amz_target),
                param[UUID]("Idempotency-Key", uuid4()),
            ],
            auth_scheme=self._auth.sigv4,
            decoder=empty_response,
            error_mapper=put_repository_catalog_data_error_mapper,
            request_options=request_options,
        )

    def start_image_scan(
        self, x_amz_target: XAmzTargetStartImageScanOrStr, *, request_options: RequestOptionsOrDict | None = None
    ) -> ApiResult[None, StartImageScanErrorBody]:
        """Starts a basic image vulnerability scan. A basic image scan can only be started once per 24 hours on an
        individual image. This limit includes if an image was scanned on initial push. You can start up to 100,000 basic
        scans per 24 hours. This limit includes both scans on initial push and scans initiated by the StartImageScan
        API. For more information, see Basic scanning in the Amazon Elastic Container Registry User Guide.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="POST",
            url_template=self._server.default("/#StartImageScan"),
            headers=[
                param[XAmzTargetStartImageScanOrStr]("X-Amz-Target", x_amz_target),
                param[UUID]("Idempotency-Key", uuid4()),
            ],
            auth_scheme=self._auth.sigv4,
            decoder=empty_response,
            error_mapper=start_image_scan_error_mapper,
            request_options=request_options,
        )

    def start_lifecycle_policy_preview(
        self,
        x_amz_target: XAmzTargetStartLifecyclePolicyPreviewOrStr,
        *,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ApiResult[None, StartLifecyclePolicyPreviewErrorBody]:
        """Starts a preview of a lifecycle policy for the specified repository. This allows you to see the results
        before associating the lifecycle policy with the repository.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="POST",
            url_template=self._server.default("/#StartLifecyclePolicyPreview"),
            headers=[
                param[XAmzTargetStartLifecyclePolicyPreviewOrStr]("X-Amz-Target", x_amz_target),
                param[UUID]("Idempotency-Key", uuid4()),
            ],
            auth_scheme=self._auth.sigv4,
            decoder=empty_response,
            error_mapper=start_lifecycle_policy_preview_error_mapper,
            request_options=request_options,
        )

    def tag_resource(
        self, x_amz_target: XAmzTargetTagResourceOrStr, *, request_options: RequestOptionsOrDict | None = None
    ) -> ApiResult[None, TagResourceErrorBody]:
        """Adds specified tags to a resource with the specified ARN. Existing tags on a resource are not changed if they
        are not specified in the request parameters.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="POST",
            url_template=self._server.default("/#TagResource"),
            headers=[
                param[XAmzTargetTagResourceOrStr]("X-Amz-Target", x_amz_target),
                param[UUID]("Idempotency-Key", uuid4()),
            ],
            auth_scheme=self._auth.sigv4,
            decoder=empty_response,
            error_mapper=tag_resource_error_mapper,
            request_options=request_options,
        )

    def untag_resource(
        self, x_amz_target: XAmzTargetUntagResourceOrStr, *, request_options: RequestOptionsOrDict | None = None
    ) -> ApiResult[None, UntagResourceErrorBody]:
        """Deletes specified tags from a resource.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="POST",
            url_template=self._server.default("/#UntagResource"),
            headers=[
                param[XAmzTargetUntagResourceOrStr]("X-Amz-Target", x_amz_target),
                param[UUID]("Idempotency-Key", uuid4()),
            ],
            auth_scheme=self._auth.sigv4,
            decoder=empty_response,
            error_mapper=untag_resource_error_mapper,
            request_options=request_options,
        )

    def update_image_storage_class(
        self,
        x_amz_target: XAmzTargetUpdateImageStorageClassOrStr,
        *,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ApiResult[None, UpdateImageStorageClassErrorBody]:
        """Transitions an image between storage classes. You can transition images from Amazon ECR standard storage
        class to Amazon ECR archival storage class for long-term storage, or restore archived images back to Amazon ECR
        standard.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="POST",
            url_template=self._server.default("/#UpdateImageStorageClass"),
            headers=[
                param[XAmzTargetUpdateImageStorageClassOrStr]("X-Amz-Target", x_amz_target),
                param[UUID]("Idempotency-Key", uuid4()),
            ],
            auth_scheme=self._auth.sigv4,
            decoder=empty_response,
            error_mapper=update_image_storage_class_error_mapper,
            request_options=request_options,
        )

    def upload_layer_part(
        self, x_amz_target: XAmzTargetUploadLayerPartOrStr, *, request_options: RequestOptionsOrDict | None = None
    ) -> ApiResult[None, UploadLayerPartErrorBody]:
        """Uploads an image layer part to Amazon ECR. When an image is pushed, each new image layer is uploaded in
        parts. The maximum size of each image layer part can be 20971520 bytes (or about 20MB). The UploadLayerPart API
        is called once per each new image layer part. This operation is used by the Amazon ECR proxy and is not
        generally used by customers for pulling and pushing images. In most cases, you should use the docker CLI to
        pull, tag, and push images.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="POST",
            url_template=self._server.default("/#UploadLayerPart"),
            headers=[
                param[XAmzTargetUploadLayerPartOrStr]("X-Amz-Target", x_amz_target),
                param[UUID]("Idempotency-Key", uuid4()),
            ],
            auth_scheme=self._auth.sigv4,
            decoder=empty_response,
            error_mapper=upload_layer_part_error_mapper,
            request_options=request_options,
        )


class AsyncOperationsWithRawResponse(SecuredRawResponse[AsyncRawClient, Server, AsyncAuthSchemes]):
    async def batch_check_layer_availability(
        self,
        x_amz_target: XAmzTargetBatchCheckLayerAvailabilityOrStr,
        *,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[None, BatchCheckLayerAvailabilityErrorBody]:
        """Checks the availability of one or more image layers in a repository. When an image is pushed to a repository,
        each image layer is checked to verify if it has been uploaded before. If it has been uploaded, then the image
        layer is skipped. This operation is used by the Amazon ECR proxy and is not generally used by customers for
        pulling and pushing images. In most cases, you should use the docker CLI to pull, tag, and push images.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="POST",
            url_template=self._server.default("/#BatchCheckLayerAvailability"),
            headers=[
                param[XAmzTargetBatchCheckLayerAvailabilityOrStr]("X-Amz-Target", x_amz_target),
                param[UUID]("Idempotency-Key", uuid4()),
            ],
            auth_scheme=self._auth.sigv4,
            decoder=async_empty_response,
            error_mapper=batch_check_layer_availability_error_mapper,
            request_options=request_options,
        )

    async def batch_delete_image(
        self, x_amz_target: XAmzTargetBatchDeleteImageOrStr, *, request_options: AsyncRequestOptionsOrDict | None = None
    ) -> ApiResult[None, BatchDeleteImageErrorBody]:
        """Deletes a list of specified images within a repository. Images are specified with either an imageTag or
        imageDigest. You can remove a tag from an image by specifying the image's tag in your request. When you remove
        the last tag from an image, the image is deleted from your repository. You can completely delete an image (and
        all of its tags) by specifying the image's digest in your request.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="POST",
            url_template=self._server.default("/#BatchDeleteImage"),
            headers=[
                param[XAmzTargetBatchDeleteImageOrStr]("X-Amz-Target", x_amz_target),
                param[UUID]("Idempotency-Key", uuid4()),
            ],
            auth_scheme=self._auth.sigv4,
            decoder=async_empty_response,
            error_mapper=batch_delete_image_error_mapper,
            request_options=request_options,
        )

    async def batch_get_repository_scanning_configuration(
        self,
        x_amz_target: XAmzTargetBatchGetRepositoryScanningConfigurationOrStr,
        *,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[None, BatchGetRepositoryScanningConfigurationErrorBody]:
        """Gets the scanning configuration for one or more repositories.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="POST",
            url_template=self._server.default("/#BatchGetRepositoryScanningConfiguration"),
            headers=[
                param[XAmzTargetBatchGetRepositoryScanningConfigurationOrStr]("X-Amz-Target", x_amz_target),
                param[UUID]("Idempotency-Key", uuid4()),
            ],
            auth_scheme=self._auth.sigv4,
            decoder=async_empty_response,
            error_mapper=batch_get_repository_scanning_configuration_error_mapper,
            request_options=request_options,
        )

    async def complete_layer_upload(
        self,
        x_amz_target: XAmzTargetAmazonElasticContainerRegistryOperationsApiOrStr,
        *,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[None, CompleteLayerUploadErrorBody]:
        """Informs Amazon ECR that the image layer upload has completed for a specified registry, repository name, and
        upload ID. You can optionally provide a sha256 digest of the image layer for data validation purposes. When an
        image is pushed, the CompleteLayerUpload API is called once per each new image layer to verify that the upload
        has completed. This operation is used by the Amazon ECR proxy and is not generally used by customers for pulling
        and pushing images. In most cases, you should use the docker CLI to pull, tag, and push images.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="POST",
            url_template=self._server.default("/#CompleteLayerUpload"),
            headers=[
                param[XAmzTargetAmazonElasticContainerRegistryOperationsApiOrStr]("X-Amz-Target", x_amz_target),
                param[UUID]("Idempotency-Key", uuid4()),
            ],
            auth_scheme=self._auth.sigv4,
            decoder=async_empty_response,
            error_mapper=complete_layer_upload_error_mapper,
            request_options=request_options,
        )

    async def describe_image_replication_status(
        self,
        x_amz_target: XAmzTargetDescribeImageReplicationStatusOrStr,
        *,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[None, DescribeImageReplicationStatusErrorBody]:
        """Returns the replication status for a specified image.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="POST",
            url_template=self._server.default("/#DescribeImageReplicationStatus"),
            headers=[
                param[XAmzTargetDescribeImageReplicationStatusOrStr]("X-Amz-Target", x_amz_target),
                param[UUID]("Idempotency-Key", uuid4()),
            ],
            auth_scheme=self._auth.sigv4,
            decoder=async_empty_response,
            error_mapper=describe_image_replication_status_error_mapper,
            request_options=request_options,
        )

    async def describe_image_scan_findings(
        self,
        x_amz_target: XAmzTargetDescribeImageScanFindingsOrStr,
        *,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[None, DescribeImageScanFindingsErrorBody]:
        """Returns the scan findings for the specified image.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="POST",
            url_template=self._server.default("/#DescribeImageScanFindings"),
            headers=[
                param[XAmzTargetDescribeImageScanFindingsOrStr]("X-Amz-Target", x_amz_target),
                param[UUID]("Idempotency-Key", uuid4()),
            ],
            auth_scheme=self._auth.sigv4,
            decoder=async_empty_response,
            error_mapper=describe_image_scan_findings_error_mapper,
            request_options=request_options,
        )

    async def describe_image_signing_status(
        self,
        x_amz_target: XAmzTargetDescribeImageSigningStatusOrStr,
        *,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[None, DescribeImageSigningStatusErrorBody]:
        """Returns the signing status for a specified image. If the image matched signing rules that reference different
        signing profiles, a status is returned for each profile. For more information, see Managed signing in the Amazon
        Elastic Container Registry User Guide.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="POST",
            url_template=self._server.default("/#DescribeImageSigningStatus"),
            headers=[
                param[XAmzTargetDescribeImageSigningStatusOrStr]("X-Amz-Target", x_amz_target),
                param[UUID]("Idempotency-Key", uuid4()),
            ],
            auth_scheme=self._auth.sigv4,
            decoder=async_empty_response,
            error_mapper=describe_image_signing_status_error_mapper,
            request_options=request_options,
        )

    async def describe_image_tags(
        self,
        x_amz_target: XAmzTargetDescribeImageTagsOrStr,
        *,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[None, DescribeImageTagsErrorBody]:
        """Returns the image tag details for a repository in a public registry.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="POST",
            url_template=self._server.secondary("/#DescribeImageTags"),
            headers=[
                param[XAmzTargetDescribeImageTagsOrStr]("X-Amz-Target", x_amz_target),
                param[UUID]("Idempotency-Key", uuid4()),
            ],
            auth_scheme=self._auth.sigv4,
            decoder=async_empty_response,
            error_mapper=describe_image_tags_error_mapper,
            request_options=request_options,
        )

    async def describe_images(
        self, x_amz_target: XAmzTargetDescribeImagesOrStr, *, request_options: AsyncRequestOptionsOrDict | None = None
    ) -> ApiResult[None, DescribeImagesErrorBody]:
        """Returns metadata about the images in a repository. Starting with Docker version 1.9, the Docker client
        compresses image layers before pushing them to a V2 Docker registry. The output of the docker images command
        shows the uncompressed image size. Therefore, Docker might return a larger image than the image shown in the
        Amazon Web Services Management Console. The new version of Amazon ECR Basic Scanning doesn't use the
        ImageDetail$imageScanFindingsSummary and ImageDetail$imageScanStatus attributes from the API response to return
        scan results. Use the DescribeImageScanFindings API instead. For more information about Amazon Web Services
        native basic scanning, see Scan images for software vulnerabilities in Amazon ECR.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="POST",
            url_template=self._server.default("/#DescribeImages"),
            headers=[
                param[XAmzTargetDescribeImagesOrStr]("X-Amz-Target", x_amz_target),
                param[UUID]("Idempotency-Key", uuid4()),
            ],
            auth_scheme=self._auth.sigv4,
            decoder=async_empty_response,
            error_mapper=describe_images_error_mapper,
            request_options=request_options,
        )

    async def describe_registries(
        self,
        x_amz_target: XAmzTargetDescribeRegistriesOrStr,
        *,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[None, DescribeRegistriesErrorBody]:
        """Returns details for a public registry.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="POST",
            url_template=self._server.secondary("/#DescribeRegistries"),
            headers=[
                param[XAmzTargetDescribeRegistriesOrStr]("X-Amz-Target", x_amz_target),
                param[UUID]("Idempotency-Key", uuid4()),
            ],
            auth_scheme=self._auth.sigv4,
            decoder=async_empty_response,
            error_mapper=describe_registries_error_mapper,
            request_options=request_options,
        )

    async def describe_registry(
        self, x_amz_target: XAmzTargetDescribeRegistryOrStr, *, request_options: AsyncRequestOptionsOrDict | None = None
    ) -> ApiResult[None, DescribeRegistryErrorBody]:
        """Describes the settings for a registry. The replication configuration for a repository can be created or
        updated with the PutReplicationConfiguration API action.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="POST",
            url_template=self._server.default("/#DescribeRegistry"),
            headers=[
                param[XAmzTargetDescribeRegistryOrStr]("X-Amz-Target", x_amz_target),
                param[UUID]("Idempotency-Key", uuid4()),
            ],
            auth_scheme=self._auth.sigv4,
            decoder=async_empty_response,
            error_mapper=describe_registry_error_mapper,
            request_options=request_options,
        )

    async def describe_replication_backfill_results(
        self,
        x_amz_target: XAmzTargetDescribeReplicationBackfillResultsOrStr,
        *,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[None, DescribeReplicationBackfillResultsErrorBody]:
        """Returns the status, progress, and per-image results for a replication backfill. The backfill to describe is
        identified by the replicationBackfillId returned by the StartReplicationBackfill operation. The per-image
        results are available only after the replication backfill reaches a terminal status.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="POST",
            url_template=self._server.default("/#DescribeReplicationBackfillResults"),
            headers=[
                param[XAmzTargetDescribeReplicationBackfillResultsOrStr]("X-Amz-Target", x_amz_target),
                param[UUID]("Idempotency-Key", uuid4()),
            ],
            auth_scheme=self._auth.sigv4,
            decoder=async_empty_response,
            error_mapper=describe_replication_backfill_results_error_mapper,
            request_options=request_options,
        )

    async def get_account_setting(
        self,
        x_amz_target: XAmzTargetGetAccountSettingOrStr,
        *,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[None, GetAccountSettingErrorBody]:
        """Retrieves the account setting value for the specified setting name.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="POST",
            url_template=self._server.default("/#GetAccountSetting"),
            headers=[
                param[XAmzTargetGetAccountSettingOrStr]("X-Amz-Target", x_amz_target),
                param[UUID]("Idempotency-Key", uuid4()),
            ],
            auth_scheme=self._auth.sigv4,
            decoder=async_empty_response,
            error_mapper=get_account_setting_error_mapper,
            request_options=request_options,
        )

    async def get_authorization_token(
        self,
        x_amz_target: XAmzTargetGetAuthorizationTokenOrStr,
        *,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[None, GetAuthorizationTokenErrorBody]:
        """Retrieves an authorization token. An authorization token represents your IAM authentication credentials and
        can be used to access any Amazon ECR registry that your IAM principal has access to. The authorization token is
        valid for 12 hours. The authorizationToken returned is a base64 encoded string that can be decoded and used in a
        docker login command to authenticate to a registry. The CLI offers an get-login-password command that simplifies
        the login process. For more information, see Registry authentication in the Amazon Elastic Container Registry
        User Guide.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="POST",
            url_template=self._server.default("/#GetAuthorizationToken"),
            headers=[
                param[XAmzTargetGetAuthorizationTokenOrStr]("X-Amz-Target", x_amz_target),
                param[UUID]("Idempotency-Key", uuid4()),
            ],
            auth_scheme=self._auth.sigv4,
            decoder=async_empty_response,
            error_mapper=get_authorization_token_error_mapper,
            request_options=request_options,
        )

    async def get_download_url_for_layer(
        self,
        x_amz_target: XAmzTargetGetDownloadUrlForLayerOrStr,
        *,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[None, GetDownloadUrlForLayerErrorBody]:
        """Retrieves the pre-signed Amazon S3 download URL corresponding to an image layer. You can only get URLs for
        image layers that are referenced in an image. When an image is pulled, the GetDownloadUrlForLayer API is called
        once per image layer that is not already cached. This operation is used by the Amazon ECR proxy and is not
        generally used by customers for pulling and pushing images. In most cases, you should use the docker CLI to
        pull, tag, and push images.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="POST",
            url_template=self._server.default("/#GetDownloadUrlForLayer"),
            headers=[
                param[XAmzTargetGetDownloadUrlForLayerOrStr]("X-Amz-Target", x_amz_target),
                param[UUID]("Idempotency-Key", uuid4()),
            ],
            auth_scheme=self._auth.sigv4,
            decoder=async_empty_response,
            error_mapper=get_download_url_for_layer_error_mapper,
            request_options=request_options,
        )

    async def get_lifecycle_policy_preview(
        self,
        x_amz_target: XAmzTargetGetLifecyclePolicyPreviewOrStr,
        *,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[None, GetLifecyclePolicyPreviewErrorBody]:
        """Retrieves the results of the lifecycle policy preview request for the specified repository.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="POST",
            url_template=self._server.default("/#GetLifecyclePolicyPreview"),
            headers=[
                param[XAmzTargetGetLifecyclePolicyPreviewOrStr]("X-Amz-Target", x_amz_target),
                param[UUID]("Idempotency-Key", uuid4()),
            ],
            auth_scheme=self._auth.sigv4,
            decoder=async_empty_response,
            error_mapper=get_lifecycle_policy_preview_error_mapper,
            request_options=request_options,
        )

    async def get_registry_catalog_data(
        self,
        x_amz_target: XAmzTargetGetRegistryCatalogDataOrStr,
        *,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[None, GetRegistryCatalogDataErrorBody]:
        """Retrieves catalog metadata for a public registry.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="POST",
            url_template=self._server.secondary("/#GetRegistryCatalogData"),
            headers=[
                param[XAmzTargetGetRegistryCatalogDataOrStr]("X-Amz-Target", x_amz_target),
                param[UUID]("Idempotency-Key", uuid4()),
            ],
            auth_scheme=self._auth.sigv4,
            decoder=async_empty_response,
            error_mapper=get_registry_catalog_data_error_mapper,
            request_options=request_options,
        )

    async def get_registry_scanning_configuration(
        self,
        x_amz_target: XAmzTargetGetRegistryScanningConfigurationOrStr,
        *,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[None, GetRegistryScanningConfigurationErrorBody]:
        """Retrieves the scanning configuration for a registry.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="POST",
            url_template=self._server.default("/#GetRegistryScanningConfiguration"),
            headers=[
                param[XAmzTargetGetRegistryScanningConfigurationOrStr]("X-Amz-Target", x_amz_target),
                param[UUID]("Idempotency-Key", uuid4()),
            ],
            auth_scheme=self._auth.sigv4,
            decoder=async_empty_response,
            error_mapper=get_registry_scanning_configuration_error_mapper,
            request_options=request_options,
        )

    async def get_repository_catalog_data(
        self,
        x_amz_target: XAmzTargetGetRepositoryCatalogDataOrStr,
        *,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[None, GetRepositoryCatalogDataErrorBody]:
        """Retrieve catalog metadata for a repository in a public registry. This metadata is displayed publicly in the
        Amazon ECR Public Gallery.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="POST",
            url_template=self._server.secondary("/#GetRepositoryCatalogData"),
            headers=[
                param[XAmzTargetGetRepositoryCatalogDataOrStr]("X-Amz-Target", x_amz_target),
                param[UUID]("Idempotency-Key", uuid4()),
            ],
            auth_scheme=self._auth.sigv4,
            decoder=async_empty_response,
            error_mapper=get_repository_catalog_data_error_mapper,
            request_options=request_options,
        )

    async def initiate_layer_upload(
        self,
        x_amz_target: XAmzTargetInitiateLayerUploadOrStr,
        *,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[None, InitiateLayerUploadErrorBody]:
        """Notifies Amazon ECR that you intend to upload an image layer. When an image is pushed, the
        InitiateLayerUpload API is called once per image layer that has not already been uploaded. Whether or not an
        image layer has been uploaded is determined by the BatchCheckLayerAvailability API action. This operation is
        used by the Amazon ECR proxy and is not generally used by customers for pulling and pushing images. In most
        cases, you should use the docker CLI to pull, tag, and push images.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="POST",
            url_template=self._server.default("/#InitiateLayerUpload"),
            headers=[
                param[XAmzTargetInitiateLayerUploadOrStr]("X-Amz-Target", x_amz_target),
                param[UUID]("Idempotency-Key", uuid4()),
            ],
            auth_scheme=self._auth.sigv4,
            decoder=async_empty_response,
            error_mapper=initiate_layer_upload_error_mapper,
            request_options=request_options,
        )

    async def list_image_referrers(
        self,
        x_amz_target: XAmzTargetListImageReferrersOrStr,
        *,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[None, ListImageReferrersErrorBody]:
        """Lists the artifacts associated with a specified subject image. The IAM principal invoking this operation must
        have the ecr:BatchGetImage permission.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="POST",
            url_template=self._server.default("/#ListImageReferrers"),
            headers=[
                param[XAmzTargetListImageReferrersOrStr]("X-Amz-Target", x_amz_target),
                param[UUID]("Idempotency-Key", uuid4()),
            ],
            auth_scheme=self._auth.sigv4,
            decoder=async_empty_response,
            error_mapper=list_image_referrers_error_mapper,
            request_options=request_options,
        )

    async def list_tags_for_resource(
        self,
        x_amz_target: XAmzTargetListTagsForResourceOrStr,
        *,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[None, ListTagsForResourceErrorBody]:
        """List the tags for an Amazon ECR resource.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="POST",
            url_template=self._server.default("/#ListTagsForResource"),
            headers=[
                param[XAmzTargetListTagsForResourceOrStr]("X-Amz-Target", x_amz_target),
                param[UUID]("Idempotency-Key", uuid4()),
            ],
            auth_scheme=self._auth.sigv4,
            decoder=async_empty_response,
            error_mapper=list_tags_for_resource_error_mapper,
            request_options=request_options,
        )

    async def put_account_setting(
        self,
        x_amz_target: XAmzTargetPutAccountSettingOrStr,
        *,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[None, PutAccountSettingErrorBody]:
        """Allows you to change the basic scan type version or registry policy scope.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="POST",
            url_template=self._server.default("/#PutAccountSetting"),
            headers=[
                param[XAmzTargetPutAccountSettingOrStr]("X-Amz-Target", x_amz_target),
                param[UUID]("Idempotency-Key", uuid4()),
            ],
            auth_scheme=self._auth.sigv4,
            decoder=async_empty_response,
            error_mapper=put_account_setting_error_mapper,
            request_options=request_options,
        )

    async def put_image_scanning_configuration(
        self,
        x_amz_target: XAmzTargetPutImageScanningConfigurationOrStr,
        *,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[None, PutImageScanningConfigurationErrorBody]:
        """The PutImageScanningConfiguration API is being deprecated, in favor of specifying the image scanning
        configuration at the registry level. For more information, see PutRegistryScanningConfiguration. Updates the
        image scanning configuration for the specified repository.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="POST",
            url_template=self._server.default("/#PutImageScanningConfiguration"),
            headers=[
                param[XAmzTargetPutImageScanningConfigurationOrStr]("X-Amz-Target", x_amz_target),
                param[UUID]("Idempotency-Key", uuid4()),
            ],
            auth_scheme=self._auth.sigv4,
            decoder=async_empty_response,
            error_mapper=put_image_scanning_configuration_error_mapper,
            request_options=request_options,
        )

    async def put_image_tag_mutability(
        self,
        x_amz_target: XAmzTargetPutImageTagMutabilityOrStr,
        *,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[None, PutImageTagMutabilityErrorBody]:
        """Updates the image tag mutability settings for the specified repository. For more information, see Image tag
        mutability in the Amazon Elastic Container Registry User Guide.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="POST",
            url_template=self._server.default("/#PutImageTagMutability"),
            headers=[
                param[XAmzTargetPutImageTagMutabilityOrStr]("X-Amz-Target", x_amz_target),
                param[UUID]("Idempotency-Key", uuid4()),
            ],
            auth_scheme=self._auth.sigv4,
            decoder=async_empty_response,
            error_mapper=put_image_tag_mutability_error_mapper,
            request_options=request_options,
        )

    async def put_registry_catalog_data(
        self,
        x_amz_target: XAmzTargetPutRegistryCatalogDataOrStr,
        *,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[None, PutRegistryCatalogDataErrorBody]:
        """Create or update the catalog data for a public registry.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="POST",
            url_template=self._server.secondary("/#PutRegistryCatalogData"),
            headers=[
                param[XAmzTargetPutRegistryCatalogDataOrStr]("X-Amz-Target", x_amz_target),
                param[UUID]("Idempotency-Key", uuid4()),
            ],
            auth_scheme=self._auth.sigv4,
            decoder=async_empty_response,
            error_mapper=put_registry_catalog_data_error_mapper,
            request_options=request_options,
        )

    async def put_registry_scanning_configuration(
        self,
        x_amz_target: XAmzTargetPutRegistryScanningConfigurationOrStr,
        *,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[None, PutRegistryScanningConfigurationErrorBody]:
        """Creates or updates the scanning configuration for your private registry.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="POST",
            url_template=self._server.default("/#PutRegistryScanningConfiguration"),
            headers=[
                param[XAmzTargetPutRegistryScanningConfigurationOrStr]("X-Amz-Target", x_amz_target),
                param[UUID]("Idempotency-Key", uuid4()),
            ],
            auth_scheme=self._auth.sigv4,
            decoder=async_empty_response,
            error_mapper=put_registry_scanning_configuration_error_mapper,
            request_options=request_options,
        )

    async def put_replication_configuration(
        self,
        x_amz_target: XAmzTargetPutReplicationConfigurationOrStr,
        *,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[None, PutReplicationConfigurationErrorBody]:
        """Creates or updates the replication configuration for a registry. The existing replication configuration for a
        repository can be retrieved with the DescribeRegistry API action. The first time the PutReplicationConfiguration
        API is called, a service-linked IAM role is created in your account for the replication process. For more
        information, see Using service-linked roles for Amazon ECR in the Amazon Elastic Container Registry User Guide.
        For more information on the custom role for replication, see Creating an IAM role for replication. When
        configuring cross-account replication, the destination account must grant the source account permission to
        replicate. This permission is controlled using a registry permissions policy. For more information, see
        PutRegistryPolicy.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="POST",
            url_template=self._server.default("/#PutReplicationConfiguration"),
            headers=[
                param[XAmzTargetPutReplicationConfigurationOrStr]("X-Amz-Target", x_amz_target),
                param[UUID]("Idempotency-Key", uuid4()),
            ],
            auth_scheme=self._auth.sigv4,
            decoder=async_empty_response,
            error_mapper=put_replication_configuration_error_mapper,
            request_options=request_options,
        )

    async def put_repository_catalog_data(
        self,
        x_amz_target: XAmzTargetPutRepositoryCatalogDataOrStr,
        *,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[None, PutRepositoryCatalogDataErrorBody]:
        """Creates or updates the catalog data for a repository in a public registry.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="POST",
            url_template=self._server.secondary("/#PutRepositoryCatalogData"),
            headers=[
                param[XAmzTargetPutRepositoryCatalogDataOrStr]("X-Amz-Target", x_amz_target),
                param[UUID]("Idempotency-Key", uuid4()),
            ],
            auth_scheme=self._auth.sigv4,
            decoder=async_empty_response,
            error_mapper=put_repository_catalog_data_error_mapper,
            request_options=request_options,
        )

    async def start_image_scan(
        self, x_amz_target: XAmzTargetStartImageScanOrStr, *, request_options: AsyncRequestOptionsOrDict | None = None
    ) -> ApiResult[None, StartImageScanErrorBody]:
        """Starts a basic image vulnerability scan. A basic image scan can only be started once per 24 hours on an
        individual image. This limit includes if an image was scanned on initial push. You can start up to 100,000 basic
        scans per 24 hours. This limit includes both scans on initial push and scans initiated by the StartImageScan
        API. For more information, see Basic scanning in the Amazon Elastic Container Registry User Guide.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="POST",
            url_template=self._server.default("/#StartImageScan"),
            headers=[
                param[XAmzTargetStartImageScanOrStr]("X-Amz-Target", x_amz_target),
                param[UUID]("Idempotency-Key", uuid4()),
            ],
            auth_scheme=self._auth.sigv4,
            decoder=async_empty_response,
            error_mapper=start_image_scan_error_mapper,
            request_options=request_options,
        )

    async def start_lifecycle_policy_preview(
        self,
        x_amz_target: XAmzTargetStartLifecyclePolicyPreviewOrStr,
        *,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[None, StartLifecyclePolicyPreviewErrorBody]:
        """Starts a preview of a lifecycle policy for the specified repository. This allows you to see the results
        before associating the lifecycle policy with the repository.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="POST",
            url_template=self._server.default("/#StartLifecyclePolicyPreview"),
            headers=[
                param[XAmzTargetStartLifecyclePolicyPreviewOrStr]("X-Amz-Target", x_amz_target),
                param[UUID]("Idempotency-Key", uuid4()),
            ],
            auth_scheme=self._auth.sigv4,
            decoder=async_empty_response,
            error_mapper=start_lifecycle_policy_preview_error_mapper,
            request_options=request_options,
        )

    async def tag_resource(
        self, x_amz_target: XAmzTargetTagResourceOrStr, *, request_options: AsyncRequestOptionsOrDict | None = None
    ) -> ApiResult[None, TagResourceErrorBody]:
        """Adds specified tags to a resource with the specified ARN. Existing tags on a resource are not changed if they
        are not specified in the request parameters.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="POST",
            url_template=self._server.default("/#TagResource"),
            headers=[
                param[XAmzTargetTagResourceOrStr]("X-Amz-Target", x_amz_target),
                param[UUID]("Idempotency-Key", uuid4()),
            ],
            auth_scheme=self._auth.sigv4,
            decoder=async_empty_response,
            error_mapper=tag_resource_error_mapper,
            request_options=request_options,
        )

    async def untag_resource(
        self, x_amz_target: XAmzTargetUntagResourceOrStr, *, request_options: AsyncRequestOptionsOrDict | None = None
    ) -> ApiResult[None, UntagResourceErrorBody]:
        """Deletes specified tags from a resource.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="POST",
            url_template=self._server.default("/#UntagResource"),
            headers=[
                param[XAmzTargetUntagResourceOrStr]("X-Amz-Target", x_amz_target),
                param[UUID]("Idempotency-Key", uuid4()),
            ],
            auth_scheme=self._auth.sigv4,
            decoder=async_empty_response,
            error_mapper=untag_resource_error_mapper,
            request_options=request_options,
        )

    async def update_image_storage_class(
        self,
        x_amz_target: XAmzTargetUpdateImageStorageClassOrStr,
        *,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[None, UpdateImageStorageClassErrorBody]:
        """Transitions an image between storage classes. You can transition images from Amazon ECR standard storage
        class to Amazon ECR archival storage class for long-term storage, or restore archived images back to Amazon ECR
        standard.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="POST",
            url_template=self._server.default("/#UpdateImageStorageClass"),
            headers=[
                param[XAmzTargetUpdateImageStorageClassOrStr]("X-Amz-Target", x_amz_target),
                param[UUID]("Idempotency-Key", uuid4()),
            ],
            auth_scheme=self._auth.sigv4,
            decoder=async_empty_response,
            error_mapper=update_image_storage_class_error_mapper,
            request_options=request_options,
        )

    async def upload_layer_part(
        self, x_amz_target: XAmzTargetUploadLayerPartOrStr, *, request_options: AsyncRequestOptionsOrDict | None = None
    ) -> ApiResult[None, UploadLayerPartErrorBody]:
        """Uploads an image layer part to Amazon ECR. When an image is pushed, each new image layer is uploaded in
        parts. The maximum size of each image layer part can be 20971520 bytes (or about 20MB). The UploadLayerPart API
        is called once per each new image layer part. This operation is used by the Amazon ECR proxy and is not
        generally used by customers for pulling and pushing images. In most cases, you should use the docker CLI to
        pull, tag, and push images.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="POST",
            url_template=self._server.default("/#UploadLayerPart"),
            headers=[
                param[XAmzTargetUploadLayerPartOrStr]("X-Amz-Target", x_amz_target),
                param[UUID]("Idempotency-Key", uuid4()),
            ],
            auth_scheme=self._auth.sigv4,
            decoder=async_empty_response,
            error_mapper=upload_layer_part_error_mapper,
            request_options=request_options,
        )
