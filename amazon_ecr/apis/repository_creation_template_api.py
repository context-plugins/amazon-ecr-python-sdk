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
from ..errors.create_repository_creation_template_error import (
    CreateRepositoryCreationTemplateErrorBody,
    create_repository_creation_template_error_mapper,
)
from ..errors.delete_repository_creation_template_error import (
    DeleteRepositoryCreationTemplateErrorBody,
    delete_repository_creation_template_error_mapper,
)
from ..errors.describe_repository_creation_templates_error import (
    DescribeRepositoryCreationTemplatesErrorBody,
    describe_repository_creation_templates_error_mapper,
)
from ..errors.update_repository_creation_template_error import (
    UpdateRepositoryCreationTemplateErrorBody,
    update_repository_creation_template_error_mapper,
)
from ..models.enums.x_amz_target_amazon_elastic_container_registry_repository_creation_template_api import (
    XAmzTargetAmazonElasticContainerRegistryRepositoryCreationTemplateApiOrStr,
)
from ..models.enums.x_amz_target_delete_repository_creation_template import (
    XAmzTargetDeleteRepositoryCreationTemplateOrStr,
)
from ..models.enums.x_amz_target_describe_repository_creation_templates import (
    XAmzTargetDescribeRepositoryCreationTemplatesOrStr,
)
from ..models.enums.x_amz_target_update_repository_creation_template import (
    XAmzTargetUpdateRepositoryCreationTemplateOrStr,
)
from ..server.server import Server


class RepositoryCreationTemplateApi:
    def __init__(self, client: RawClient, server: Server, auth: AuthSchemes) -> None:
        self._with_raw_response = RepositoryCreationTemplateApiWithRawResponse(client, server, auth)

    def create_repository_creation_template(
        self,
        x_amz_target: XAmzTargetAmazonElasticContainerRegistryRepositoryCreationTemplateApiOrStr,
        *,
        request_options: RequestOptionsOrDict | None = None,
    ) -> None:
        """Creates a repository creation template. This template is used to define the settings for repositories created
        by Amazon ECR on your behalf. For example, repositories created through pull through cache actions. For more
        information, see Private repository creation templates in the Amazon Elastic Container Registry User Guide.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: InvalidParameterException; LimitExceededException; TemplateAlreadyExistsException;
                ValidationException ServerException ``error`` is ``RawError``."""
        return unwrap(
            self._with_raw_response.create_repository_creation_template(x_amz_target, request_options=request_options)
        )

    def delete_repository_creation_template(
        self,
        x_amz_target: XAmzTargetDeleteRepositoryCreationTemplateOrStr,
        *,
        request_options: RequestOptionsOrDict | None = None,
    ) -> None:
        """Deletes a repository creation template.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: InvalidParameterException; TemplateNotFoundException; ValidationException ServerException
                ``error`` is ``RawError``."""
        return unwrap(
            self._with_raw_response.delete_repository_creation_template(x_amz_target, request_options=request_options)
        )

    def describe_repository_creation_templates(
        self,
        x_amz_target: XAmzTargetDescribeRepositoryCreationTemplatesOrStr,
        *,
        request_options: RequestOptionsOrDict | None = None,
    ) -> None:
        """Returns details about the repository creation templates in a registry. The prefixes request parameter can be
        used to return the details for a specific repository creation template.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: InvalidParameterException; ValidationException ServerException ``error`` is ``RawError``."""
        return unwrap(
            self._with_raw_response.describe_repository_creation_templates(
                x_amz_target, request_options=request_options
            ),
        )

    def update_repository_creation_template(
        self,
        x_amz_target: XAmzTargetUpdateRepositoryCreationTemplateOrStr,
        *,
        request_options: RequestOptionsOrDict | None = None,
    ) -> None:
        """Updates an existing repository creation template.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: InvalidParameterException; TemplateNotFoundException; ValidationException ServerException
                ``error`` is ``RawError``."""
        return unwrap(
            self._with_raw_response.update_repository_creation_template(x_amz_target, request_options=request_options)
        )

    @property
    def with_raw_response(self) -> RepositoryCreationTemplateApiWithRawResponse:
        return self._with_raw_response


class AsyncRepositoryCreationTemplateApi:
    def __init__(self, client: AsyncRawClient, server: Server, auth: AsyncAuthSchemes) -> None:
        self._with_raw_response = AsyncRepositoryCreationTemplateApiWithRawResponse(client, server, auth)

    async def create_repository_creation_template(
        self,
        x_amz_target: XAmzTargetAmazonElasticContainerRegistryRepositoryCreationTemplateApiOrStr,
        *,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> None:
        """Creates a repository creation template. This template is used to define the settings for repositories created
        by Amazon ECR on your behalf. For example, repositories created through pull through cache actions. For more
        information, see Private repository creation templates in the Amazon Elastic Container Registry User Guide.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: InvalidParameterException; LimitExceededException; TemplateAlreadyExistsException;
                ValidationException ServerException ``error`` is ``RawError``."""
        return unwrap(
            await self._with_raw_response.create_repository_creation_template(
                x_amz_target, request_options=request_options
            ),
        )

    async def delete_repository_creation_template(
        self,
        x_amz_target: XAmzTargetDeleteRepositoryCreationTemplateOrStr,
        *,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> None:
        """Deletes a repository creation template.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: InvalidParameterException; TemplateNotFoundException; ValidationException ServerException
                ``error`` is ``RawError``."""
        return unwrap(
            await self._with_raw_response.delete_repository_creation_template(
                x_amz_target, request_options=request_options
            ),
        )

    async def describe_repository_creation_templates(
        self,
        x_amz_target: XAmzTargetDescribeRepositoryCreationTemplatesOrStr,
        *,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> None:
        """Returns details about the repository creation templates in a registry. The prefixes request parameter can be
        used to return the details for a specific repository creation template.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: InvalidParameterException; ValidationException ServerException ``error`` is ``RawError``."""
        return unwrap(
            await self._with_raw_response.describe_repository_creation_templates(
                x_amz_target, request_options=request_options
            ),
        )

    async def update_repository_creation_template(
        self,
        x_amz_target: XAmzTargetUpdateRepositoryCreationTemplateOrStr,
        *,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> None:
        """Updates an existing repository creation template.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: InvalidParameterException; TemplateNotFoundException; ValidationException ServerException
                ``error`` is ``RawError``."""
        return unwrap(
            await self._with_raw_response.update_repository_creation_template(
                x_amz_target, request_options=request_options
            ),
        )

    @property
    def with_raw_response(self) -> AsyncRepositoryCreationTemplateApiWithRawResponse:
        return self._with_raw_response


class RepositoryCreationTemplateApiWithRawResponse(SecuredRawResponse[RawClient, Server, AuthSchemes]):
    def create_repository_creation_template(
        self,
        x_amz_target: XAmzTargetAmazonElasticContainerRegistryRepositoryCreationTemplateApiOrStr,
        *,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ApiResult[None, CreateRepositoryCreationTemplateErrorBody]:
        """Creates a repository creation template. This template is used to define the settings for repositories created
        by Amazon ECR on your behalf. For example, repositories created through pull through cache actions. For more
        information, see Private repository creation templates in the Amazon Elastic Container Registry User Guide.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="POST",
            url_template=self._server.default("/#CreateRepositoryCreationTemplate"),
            headers=[
                param[XAmzTargetAmazonElasticContainerRegistryRepositoryCreationTemplateApiOrStr](
                    "X-Amz-Target", x_amz_target
                ),
                param[UUID]("Idempotency-Key", uuid4()),
            ],
            auth_scheme=self._auth.sigv4,
            decoder=empty_response,
            error_mapper=create_repository_creation_template_error_mapper,
            request_options=request_options,
        )

    def delete_repository_creation_template(
        self,
        x_amz_target: XAmzTargetDeleteRepositoryCreationTemplateOrStr,
        *,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ApiResult[None, DeleteRepositoryCreationTemplateErrorBody]:
        """Deletes a repository creation template.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="POST",
            url_template=self._server.default("/#DeleteRepositoryCreationTemplate"),
            headers=[
                param[XAmzTargetDeleteRepositoryCreationTemplateOrStr]("X-Amz-Target", x_amz_target),
                param[UUID]("Idempotency-Key", uuid4()),
            ],
            auth_scheme=self._auth.sigv4,
            decoder=empty_response,
            error_mapper=delete_repository_creation_template_error_mapper,
            request_options=request_options,
        )

    def describe_repository_creation_templates(
        self,
        x_amz_target: XAmzTargetDescribeRepositoryCreationTemplatesOrStr,
        *,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ApiResult[None, DescribeRepositoryCreationTemplatesErrorBody]:
        """Returns details about the repository creation templates in a registry. The prefixes request parameter can be
        used to return the details for a specific repository creation template.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="POST",
            url_template=self._server.default("/#DescribeRepositoryCreationTemplates"),
            headers=[
                param[XAmzTargetDescribeRepositoryCreationTemplatesOrStr]("X-Amz-Target", x_amz_target),
                param[UUID]("Idempotency-Key", uuid4()),
            ],
            auth_scheme=self._auth.sigv4,
            decoder=empty_response,
            error_mapper=describe_repository_creation_templates_error_mapper,
            request_options=request_options,
        )

    def update_repository_creation_template(
        self,
        x_amz_target: XAmzTargetUpdateRepositoryCreationTemplateOrStr,
        *,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ApiResult[None, UpdateRepositoryCreationTemplateErrorBody]:
        """Updates an existing repository creation template.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="POST",
            url_template=self._server.default("/#UpdateRepositoryCreationTemplate"),
            headers=[
                param[XAmzTargetUpdateRepositoryCreationTemplateOrStr]("X-Amz-Target", x_amz_target),
                param[UUID]("Idempotency-Key", uuid4()),
            ],
            auth_scheme=self._auth.sigv4,
            decoder=empty_response,
            error_mapper=update_repository_creation_template_error_mapper,
            request_options=request_options,
        )


class AsyncRepositoryCreationTemplateApiWithRawResponse(SecuredRawResponse[AsyncRawClient, Server, AsyncAuthSchemes]):
    async def create_repository_creation_template(
        self,
        x_amz_target: XAmzTargetAmazonElasticContainerRegistryRepositoryCreationTemplateApiOrStr,
        *,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[None, CreateRepositoryCreationTemplateErrorBody]:
        """Creates a repository creation template. This template is used to define the settings for repositories created
        by Amazon ECR on your behalf. For example, repositories created through pull through cache actions. For more
        information, see Private repository creation templates in the Amazon Elastic Container Registry User Guide.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="POST",
            url_template=self._server.default("/#CreateRepositoryCreationTemplate"),
            headers=[
                param[XAmzTargetAmazonElasticContainerRegistryRepositoryCreationTemplateApiOrStr](
                    "X-Amz-Target", x_amz_target
                ),
                param[UUID]("Idempotency-Key", uuid4()),
            ],
            auth_scheme=self._auth.sigv4,
            decoder=async_empty_response,
            error_mapper=create_repository_creation_template_error_mapper,
            request_options=request_options,
        )

    async def delete_repository_creation_template(
        self,
        x_amz_target: XAmzTargetDeleteRepositoryCreationTemplateOrStr,
        *,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[None, DeleteRepositoryCreationTemplateErrorBody]:
        """Deletes a repository creation template.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="POST",
            url_template=self._server.default("/#DeleteRepositoryCreationTemplate"),
            headers=[
                param[XAmzTargetDeleteRepositoryCreationTemplateOrStr]("X-Amz-Target", x_amz_target),
                param[UUID]("Idempotency-Key", uuid4()),
            ],
            auth_scheme=self._auth.sigv4,
            decoder=async_empty_response,
            error_mapper=delete_repository_creation_template_error_mapper,
            request_options=request_options,
        )

    async def describe_repository_creation_templates(
        self,
        x_amz_target: XAmzTargetDescribeRepositoryCreationTemplatesOrStr,
        *,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[None, DescribeRepositoryCreationTemplatesErrorBody]:
        """Returns details about the repository creation templates in a registry. The prefixes request parameter can be
        used to return the details for a specific repository creation template.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="POST",
            url_template=self._server.default("/#DescribeRepositoryCreationTemplates"),
            headers=[
                param[XAmzTargetDescribeRepositoryCreationTemplatesOrStr]("X-Amz-Target", x_amz_target),
                param[UUID]("Idempotency-Key", uuid4()),
            ],
            auth_scheme=self._auth.sigv4,
            decoder=async_empty_response,
            error_mapper=describe_repository_creation_templates_error_mapper,
            request_options=request_options,
        )

    async def update_repository_creation_template(
        self,
        x_amz_target: XAmzTargetUpdateRepositoryCreationTemplateOrStr,
        *,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[None, UpdateRepositoryCreationTemplateErrorBody]:
        """Updates an existing repository creation template.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="POST",
            url_template=self._server.default("/#UpdateRepositoryCreationTemplate"),
            headers=[
                param[XAmzTargetUpdateRepositoryCreationTemplateOrStr]("X-Amz-Target", x_amz_target),
                param[UUID]("Idempotency-Key", uuid4()),
            ],
            auth_scheme=self._auth.sigv4,
            decoder=async_empty_response,
            error_mapper=update_repository_creation_template_error_mapper,
            request_options=request_options,
        )
