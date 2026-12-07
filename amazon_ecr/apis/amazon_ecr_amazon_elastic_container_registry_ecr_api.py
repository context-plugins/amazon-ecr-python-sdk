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
from ..errors.batch_get_image_error import BatchGetImageErrorBody, batch_get_image_error_mapper
from ..errors.create_repository_error import CreateRepositoryErrorBody, create_repository_error_mapper
from ..errors.delete_repository_error import DeleteRepositoryErrorBody, delete_repository_error_mapper
from ..errors.describe_repositories_error import DescribeRepositoriesErrorBody, describe_repositories_error_mapper
from ..errors.list_images_error import ListImagesErrorBody, list_images_error_mapper
from ..errors.put_image_error import PutImageErrorBody, put_image_error_mapper
from ..models.enums.x_amz_target import XAmzTargetOrStr
from ..models.enums.x_amz_target_create_repository import XAmzTargetCreateRepositoryOrStr
from ..models.enums.x_amz_target_delete_repository import XAmzTargetDeleteRepositoryOrStr
from ..models.enums.x_amz_target_describe_repositories import XAmzTargetDescribeRepositoriesOrStr
from ..models.enums.x_amz_target_list_images import XAmzTargetListImagesOrStr
from ..models.enums.x_amz_target_put_image import XAmzTargetPutImageOrStr
from ..server.server import Server


class AmazonEcrAmazonElasticContainerRegistryEcrApi:
    def __init__(self, client: RawClient, server: Server, auth: AuthSchemes) -> None:
        self._with_raw_response = AmazonEcrAmazonElasticContainerRegistryEcrApiWithRawResponse(client, server, auth)

    def batch_get_image(
        self, x_amz_target: XAmzTargetOrStr, *, request_options: RequestOptionsOrDict | None = None
    ) -> None:
        """Gets detailed information for an image. Images are specified with either an imageTag or imageDigest. When an
        image is pulled, the BatchGetImage API is called once to retrieve the image manifest.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: InvalidParameterException; LimitExceededException; RepositoryNotFoundException;
                UnableToGetUpstreamImageException ServerException ``error`` is ``RawError``."""
        return unwrap(self._with_raw_response.batch_get_image(x_amz_target, request_options=request_options))

    def create_repository(
        self, x_amz_target: XAmzTargetCreateRepositoryOrStr, *, request_options: RequestOptionsOrDict | None = None
    ) -> None:
        """Creates a repository. For more information, see Amazon ECR repositories in the Amazon Elastic Container
        Registry User Guide.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: InvalidParameterException; InvalidTagParameterException; KmsException; LimitExceededException;
                RepositoryAlreadyExistsException; TooManyTagsException ServerException ``error`` is ``RawError``."""
        return unwrap(self._with_raw_response.create_repository(x_amz_target, request_options=request_options))

    def delete_repository(
        self, x_amz_target: XAmzTargetDeleteRepositoryOrStr, *, request_options: RequestOptionsOrDict | None = None
    ) -> None:
        """Deletes a repository. If the repository isn't empty, you must either delete the contents of the repository or
        use the force option to delete the repository and have Amazon ECR delete all of its contents on your behalf.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: InvalidParameterException; KmsException; RepositoryNotEmptyException; RepositoryNotFoundException
                ServerException ``error`` is ``RawError``."""
        return unwrap(self._with_raw_response.delete_repository(x_amz_target, request_options=request_options))

    def describe_repositories(
        self, x_amz_target: XAmzTargetDescribeRepositoriesOrStr, *, request_options: RequestOptionsOrDict | None = None
    ) -> None:
        """Describes image repositories in a registry.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: InvalidParameterException; RepositoryNotFoundException ServerException ``error`` is
                ``RawError``."""
        return unwrap(self._with_raw_response.describe_repositories(x_amz_target, request_options=request_options))

    def list_images(
        self, x_amz_target: XAmzTargetListImagesOrStr, *, request_options: RequestOptionsOrDict | None = None
    ) -> None:
        """Lists all the image IDs for the specified repository. You can filter images based on whether or not they are
        tagged by using the tagStatus filter and specifying either TAGGED, UNTAGGED or ANY. For example, you can filter
        your results to return only UNTAGGED images and then pipe that result to a BatchDeleteImage operation to delete
        them. Or, you can filter your results to return only TAGGED images to list all of the tags in your repository.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: InvalidParameterException; RepositoryNotFoundException ServerException ``error`` is
                ``RawError``."""
        return unwrap(self._with_raw_response.list_images(x_amz_target, request_options=request_options))

    def put_image(
        self, x_amz_target: XAmzTargetPutImageOrStr, *, request_options: RequestOptionsOrDict | None = None
    ) -> None:
        """Creates or updates the image manifest and tags associated with an image. When an image is pushed and all new
        image layers have been uploaded, the PutImage API is called once to create or update the image manifest and the
        tags associated with the image. This operation is used by the Amazon ECR proxy and is not generally used by
        customers for pulling and pushing images. In most cases, you should use the docker CLI to pull, tag, and push
        images.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: ImageAlreadyExistsException; ImageDigestDoesNotMatchException; ImageTagAlreadyExistsException;
                InvalidParameterException; KmsException; LayersNotFoundException; LimitExceededException;
                ReferencedImagesNotFoundException; RepositoryNotFoundException ServerException ``error`` is
                ``RawError``."""
        return unwrap(self._with_raw_response.put_image(x_amz_target, request_options=request_options))

    @property
    def with_raw_response(self) -> AmazonEcrAmazonElasticContainerRegistryEcrApiWithRawResponse:
        return self._with_raw_response


class AsyncAmazonEcrAmazonElasticContainerRegistryEcrApi:
    def __init__(self, client: AsyncRawClient, server: Server, auth: AsyncAuthSchemes) -> None:
        self._with_raw_response = AsyncAmazonEcrAmazonElasticContainerRegistryEcrApiWithRawResponse(
            client, server, auth
        )

    async def batch_get_image(
        self, x_amz_target: XAmzTargetOrStr, *, request_options: AsyncRequestOptionsOrDict | None = None
    ) -> None:
        """Gets detailed information for an image. Images are specified with either an imageTag or imageDigest. When an
        image is pulled, the BatchGetImage API is called once to retrieve the image manifest.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: InvalidParameterException; LimitExceededException; RepositoryNotFoundException;
                UnableToGetUpstreamImageException ServerException ``error`` is ``RawError``."""
        return unwrap(await self._with_raw_response.batch_get_image(x_amz_target, request_options=request_options))

    async def create_repository(
        self, x_amz_target: XAmzTargetCreateRepositoryOrStr, *, request_options: AsyncRequestOptionsOrDict | None = None
    ) -> None:
        """Creates a repository. For more information, see Amazon ECR repositories in the Amazon Elastic Container
        Registry User Guide.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: InvalidParameterException; InvalidTagParameterException; KmsException; LimitExceededException;
                RepositoryAlreadyExistsException; TooManyTagsException ServerException ``error`` is ``RawError``."""
        return unwrap(await self._with_raw_response.create_repository(x_amz_target, request_options=request_options))

    async def delete_repository(
        self, x_amz_target: XAmzTargetDeleteRepositoryOrStr, *, request_options: AsyncRequestOptionsOrDict | None = None
    ) -> None:
        """Deletes a repository. If the repository isn't empty, you must either delete the contents of the repository or
        use the force option to delete the repository and have Amazon ECR delete all of its contents on your behalf.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: InvalidParameterException; KmsException; RepositoryNotEmptyException; RepositoryNotFoundException
                ServerException ``error`` is ``RawError``."""
        return unwrap(await self._with_raw_response.delete_repository(x_amz_target, request_options=request_options))

    async def describe_repositories(
        self,
        x_amz_target: XAmzTargetDescribeRepositoriesOrStr,
        *,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> None:
        """Describes image repositories in a registry.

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
            await self._with_raw_response.describe_repositories(x_amz_target, request_options=request_options)
        )

    async def list_images(
        self, x_amz_target: XAmzTargetListImagesOrStr, *, request_options: AsyncRequestOptionsOrDict | None = None
    ) -> None:
        """Lists all the image IDs for the specified repository. You can filter images based on whether or not they are
        tagged by using the tagStatus filter and specifying either TAGGED, UNTAGGED or ANY. For example, you can filter
        your results to return only UNTAGGED images and then pipe that result to a BatchDeleteImage operation to delete
        them. Or, you can filter your results to return only TAGGED images to list all of the tags in your repository.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: InvalidParameterException; RepositoryNotFoundException ServerException ``error`` is
                ``RawError``."""
        return unwrap(await self._with_raw_response.list_images(x_amz_target, request_options=request_options))

    async def put_image(
        self, x_amz_target: XAmzTargetPutImageOrStr, *, request_options: AsyncRequestOptionsOrDict | None = None
    ) -> None:
        """Creates or updates the image manifest and tags associated with an image. When an image is pushed and all new
        image layers have been uploaded, the PutImage API is called once to create or update the image manifest and the
        tags associated with the image. This operation is used by the Amazon ECR proxy and is not generally used by
        customers for pulling and pushing images. In most cases, you should use the docker CLI to pull, tag, and push
        images.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: ImageAlreadyExistsException; ImageDigestDoesNotMatchException; ImageTagAlreadyExistsException;
                InvalidParameterException; KmsException; LayersNotFoundException; LimitExceededException;
                ReferencedImagesNotFoundException; RepositoryNotFoundException ServerException ``error`` is
                ``RawError``."""
        return unwrap(await self._with_raw_response.put_image(x_amz_target, request_options=request_options))

    @property
    def with_raw_response(self) -> AsyncAmazonEcrAmazonElasticContainerRegistryEcrApiWithRawResponse:
        return self._with_raw_response


class AmazonEcrAmazonElasticContainerRegistryEcrApiWithRawResponse(SecuredRawResponse[RawClient, Server, AuthSchemes]):
    def batch_get_image(
        self, x_amz_target: XAmzTargetOrStr, *, request_options: RequestOptionsOrDict | None = None
    ) -> ApiResult[None, BatchGetImageErrorBody]:
        """Gets detailed information for an image. Images are specified with either an imageTag or imageDigest. When an
        image is pulled, the BatchGetImage API is called once to retrieve the image manifest.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="POST",
            url_template=self._server.default("/#BatchGetImage"),
            headers=[param[XAmzTargetOrStr]("X-Amz-Target", x_amz_target), param[UUID]("Idempotency-Key", uuid4())],
            auth_scheme=self._auth.sigv4,
            decoder=empty_response,
            error_mapper=batch_get_image_error_mapper,
            request_options=request_options,
        )

    def create_repository(
        self, x_amz_target: XAmzTargetCreateRepositoryOrStr, *, request_options: RequestOptionsOrDict | None = None
    ) -> ApiResult[None, CreateRepositoryErrorBody]:
        """Creates a repository. For more information, see Amazon ECR repositories in the Amazon Elastic Container
        Registry User Guide.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="POST",
            url_template=self._server.default("/#CreateRepository"),
            headers=[
                param[XAmzTargetCreateRepositoryOrStr]("X-Amz-Target", x_amz_target),
                param[UUID]("Idempotency-Key", uuid4()),
            ],
            auth_scheme=self._auth.sigv4,
            decoder=empty_response,
            error_mapper=create_repository_error_mapper,
            request_options=request_options,
        )

    def delete_repository(
        self, x_amz_target: XAmzTargetDeleteRepositoryOrStr, *, request_options: RequestOptionsOrDict | None = None
    ) -> ApiResult[None, DeleteRepositoryErrorBody]:
        """Deletes a repository. If the repository isn't empty, you must either delete the contents of the repository or
        use the force option to delete the repository and have Amazon ECR delete all of its contents on your behalf.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="POST",
            url_template=self._server.default("/#DeleteRepository"),
            headers=[
                param[XAmzTargetDeleteRepositoryOrStr]("X-Amz-Target", x_amz_target),
                param[UUID]("Idempotency-Key", uuid4()),
            ],
            auth_scheme=self._auth.sigv4,
            decoder=empty_response,
            error_mapper=delete_repository_error_mapper,
            request_options=request_options,
        )

    def describe_repositories(
        self, x_amz_target: XAmzTargetDescribeRepositoriesOrStr, *, request_options: RequestOptionsOrDict | None = None
    ) -> ApiResult[None, DescribeRepositoriesErrorBody]:
        """Describes image repositories in a registry.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="POST",
            url_template=self._server.default("/#DescribeRepositories"),
            headers=[
                param[XAmzTargetDescribeRepositoriesOrStr]("X-Amz-Target", x_amz_target),
                param[UUID]("Idempotency-Key", uuid4()),
            ],
            auth_scheme=self._auth.sigv4,
            decoder=empty_response,
            error_mapper=describe_repositories_error_mapper,
            request_options=request_options,
        )

    def list_images(
        self, x_amz_target: XAmzTargetListImagesOrStr, *, request_options: RequestOptionsOrDict | None = None
    ) -> ApiResult[None, ListImagesErrorBody]:
        """Lists all the image IDs for the specified repository. You can filter images based on whether or not they are
        tagged by using the tagStatus filter and specifying either TAGGED, UNTAGGED or ANY. For example, you can filter
        your results to return only UNTAGGED images and then pipe that result to a BatchDeleteImage operation to delete
        them. Or, you can filter your results to return only TAGGED images to list all of the tags in your repository.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="POST",
            url_template=self._server.default("/#ListImages"),
            headers=[
                param[XAmzTargetListImagesOrStr]("X-Amz-Target", x_amz_target),
                param[UUID]("Idempotency-Key", uuid4()),
            ],
            auth_scheme=self._auth.sigv4,
            decoder=empty_response,
            error_mapper=list_images_error_mapper,
            request_options=request_options,
        )

    def put_image(
        self, x_amz_target: XAmzTargetPutImageOrStr, *, request_options: RequestOptionsOrDict | None = None
    ) -> ApiResult[None, PutImageErrorBody]:
        """Creates or updates the image manifest and tags associated with an image. When an image is pushed and all new
        image layers have been uploaded, the PutImage API is called once to create or update the image manifest and the
        tags associated with the image. This operation is used by the Amazon ECR proxy and is not generally used by
        customers for pulling and pushing images. In most cases, you should use the docker CLI to pull, tag, and push
        images.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="POST",
            url_template=self._server.default("/#PutImage"),
            headers=[
                param[XAmzTargetPutImageOrStr]("X-Amz-Target", x_amz_target),
                param[UUID]("Idempotency-Key", uuid4()),
            ],
            auth_scheme=self._auth.sigv4,
            decoder=empty_response,
            error_mapper=put_image_error_mapper,
            request_options=request_options,
        )


class AsyncAmazonEcrAmazonElasticContainerRegistryEcrApiWithRawResponse(
    SecuredRawResponse[AsyncRawClient, Server, AsyncAuthSchemes]
):
    async def batch_get_image(
        self, x_amz_target: XAmzTargetOrStr, *, request_options: AsyncRequestOptionsOrDict | None = None
    ) -> ApiResult[None, BatchGetImageErrorBody]:
        """Gets detailed information for an image. Images are specified with either an imageTag or imageDigest. When an
        image is pulled, the BatchGetImage API is called once to retrieve the image manifest.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="POST",
            url_template=self._server.default("/#BatchGetImage"),
            headers=[param[XAmzTargetOrStr]("X-Amz-Target", x_amz_target), param[UUID]("Idempotency-Key", uuid4())],
            auth_scheme=self._auth.sigv4,
            decoder=async_empty_response,
            error_mapper=batch_get_image_error_mapper,
            request_options=request_options,
        )

    async def create_repository(
        self, x_amz_target: XAmzTargetCreateRepositoryOrStr, *, request_options: AsyncRequestOptionsOrDict | None = None
    ) -> ApiResult[None, CreateRepositoryErrorBody]:
        """Creates a repository. For more information, see Amazon ECR repositories in the Amazon Elastic Container
        Registry User Guide.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="POST",
            url_template=self._server.default("/#CreateRepository"),
            headers=[
                param[XAmzTargetCreateRepositoryOrStr]("X-Amz-Target", x_amz_target),
                param[UUID]("Idempotency-Key", uuid4()),
            ],
            auth_scheme=self._auth.sigv4,
            decoder=async_empty_response,
            error_mapper=create_repository_error_mapper,
            request_options=request_options,
        )

    async def delete_repository(
        self, x_amz_target: XAmzTargetDeleteRepositoryOrStr, *, request_options: AsyncRequestOptionsOrDict | None = None
    ) -> ApiResult[None, DeleteRepositoryErrorBody]:
        """Deletes a repository. If the repository isn't empty, you must either delete the contents of the repository or
        use the force option to delete the repository and have Amazon ECR delete all of its contents on your behalf.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="POST",
            url_template=self._server.default("/#DeleteRepository"),
            headers=[
                param[XAmzTargetDeleteRepositoryOrStr]("X-Amz-Target", x_amz_target),
                param[UUID]("Idempotency-Key", uuid4()),
            ],
            auth_scheme=self._auth.sigv4,
            decoder=async_empty_response,
            error_mapper=delete_repository_error_mapper,
            request_options=request_options,
        )

    async def describe_repositories(
        self,
        x_amz_target: XAmzTargetDescribeRepositoriesOrStr,
        *,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[None, DescribeRepositoriesErrorBody]:
        """Describes image repositories in a registry.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="POST",
            url_template=self._server.default("/#DescribeRepositories"),
            headers=[
                param[XAmzTargetDescribeRepositoriesOrStr]("X-Amz-Target", x_amz_target),
                param[UUID]("Idempotency-Key", uuid4()),
            ],
            auth_scheme=self._auth.sigv4,
            decoder=async_empty_response,
            error_mapper=describe_repositories_error_mapper,
            request_options=request_options,
        )

    async def list_images(
        self, x_amz_target: XAmzTargetListImagesOrStr, *, request_options: AsyncRequestOptionsOrDict | None = None
    ) -> ApiResult[None, ListImagesErrorBody]:
        """Lists all the image IDs for the specified repository. You can filter images based on whether or not they are
        tagged by using the tagStatus filter and specifying either TAGGED, UNTAGGED or ANY. For example, you can filter
        your results to return only UNTAGGED images and then pipe that result to a BatchDeleteImage operation to delete
        them. Or, you can filter your results to return only TAGGED images to list all of the tags in your repository.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="POST",
            url_template=self._server.default("/#ListImages"),
            headers=[
                param[XAmzTargetListImagesOrStr]("X-Amz-Target", x_amz_target),
                param[UUID]("Idempotency-Key", uuid4()),
            ],
            auth_scheme=self._auth.sigv4,
            decoder=async_empty_response,
            error_mapper=list_images_error_mapper,
            request_options=request_options,
        )

    async def put_image(
        self, x_amz_target: XAmzTargetPutImageOrStr, *, request_options: AsyncRequestOptionsOrDict | None = None
    ) -> ApiResult[None, PutImageErrorBody]:
        """Creates or updates the image manifest and tags associated with an image. When an image is pushed and all new
        image layers have been uploaded, the PutImage API is called once to create or update the image manifest and the
        tags associated with the image. This operation is used by the Amazon ECR proxy and is not generally used by
        customers for pulling and pushing images. In most cases, you should use the docker CLI to pull, tag, and push
        images.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="POST",
            url_template=self._server.default("/#PutImage"),
            headers=[
                param[XAmzTargetPutImageOrStr]("X-Amz-Target", x_amz_target),
                param[UUID]("Idempotency-Key", uuid4()),
            ],
            auth_scheme=self._auth.sigv4,
            decoder=async_empty_response,
            error_mapper=put_image_error_mapper,
            request_options=request_options,
        )
