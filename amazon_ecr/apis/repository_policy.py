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
from ..errors.delete_repository_policy_error import (
    DeleteRepositoryPolicyErrorBody,
    delete_repository_policy_error_mapper,
)
from ..errors.get_repository_policy_error import GetRepositoryPolicyErrorBody, get_repository_policy_error_mapper
from ..errors.set_repository_policy_error import SetRepositoryPolicyErrorBody, set_repository_policy_error_mapper
from ..models.enums.x_amz_target_amazon_elastic_container_registry_repository_policy_api import (
    XAmzTargetAmazonElasticContainerRegistryRepositoryPolicyApiOrStr,
)
from ..models.enums.x_amz_target_get_repository_policy import XAmzTargetGetRepositoryPolicyOrStr
from ..models.enums.x_amz_target_set_repository_policy import XAmzTargetSetRepositoryPolicyOrStr
from ..server.server import Server


class RepositoryPolicy:
    def __init__(self, client: RawClient, server: Server, auth: AuthSchemes) -> None:
        self._with_raw_response = RepositoryPolicyWithRawResponse(client, server, auth)

    def delete_repository_policy(
        self,
        x_amz_target: XAmzTargetAmazonElasticContainerRegistryRepositoryPolicyApiOrStr,
        *,
        request_options: RequestOptionsOrDict | None = None,
    ) -> None:
        """Deletes the repository policy associated with the specified repository.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: InvalidParameterException; RepositoryNotFoundException; RepositoryPolicyNotFoundException
                ServerException ``error`` is ``RawError``."""
        return unwrap(self._with_raw_response.delete_repository_policy(x_amz_target, request_options=request_options))

    def get_repository_policy(
        self, x_amz_target: XAmzTargetGetRepositoryPolicyOrStr, *, request_options: RequestOptionsOrDict | None = None
    ) -> None:
        """Retrieves the repository policy for the specified repository.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: InvalidParameterException; RepositoryNotFoundException; RepositoryPolicyNotFoundException
                ServerException ``error`` is ``RawError``."""
        return unwrap(self._with_raw_response.get_repository_policy(x_amz_target, request_options=request_options))

    def set_repository_policy(
        self, x_amz_target: XAmzTargetSetRepositoryPolicyOrStr, *, request_options: RequestOptionsOrDict | None = None
    ) -> None:
        """Applies a repository policy to the specified repository to control access permissions. For more information,
        see Amazon ECR Repository policies in the Amazon Elastic Container Registry User Guide.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: InvalidParameterException; RepositoryNotFoundException ServerException ``error`` is
                ``RawError``."""
        return unwrap(self._with_raw_response.set_repository_policy(x_amz_target, request_options=request_options))

    @property
    def with_raw_response(self) -> RepositoryPolicyWithRawResponse:
        return self._with_raw_response


class AsyncRepositoryPolicy:
    def __init__(self, client: AsyncRawClient, server: Server, auth: AsyncAuthSchemes) -> None:
        self._with_raw_response = AsyncRepositoryPolicyWithRawResponse(client, server, auth)

    async def delete_repository_policy(
        self,
        x_amz_target: XAmzTargetAmazonElasticContainerRegistryRepositoryPolicyApiOrStr,
        *,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> None:
        """Deletes the repository policy associated with the specified repository.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: InvalidParameterException; RepositoryNotFoundException; RepositoryPolicyNotFoundException
                ServerException ``error`` is ``RawError``."""
        return unwrap(
            await self._with_raw_response.delete_repository_policy(x_amz_target, request_options=request_options)
        )

    async def get_repository_policy(
        self,
        x_amz_target: XAmzTargetGetRepositoryPolicyOrStr,
        *,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> None:
        """Retrieves the repository policy for the specified repository.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: InvalidParameterException; RepositoryNotFoundException; RepositoryPolicyNotFoundException
                ServerException ``error`` is ``RawError``."""
        return unwrap(
            await self._with_raw_response.get_repository_policy(x_amz_target, request_options=request_options)
        )

    async def set_repository_policy(
        self,
        x_amz_target: XAmzTargetSetRepositoryPolicyOrStr,
        *,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> None:
        """Applies a repository policy to the specified repository to control access permissions. For more information,
        see Amazon ECR Repository policies in the Amazon Elastic Container Registry User Guide.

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
            await self._with_raw_response.set_repository_policy(x_amz_target, request_options=request_options)
        )

    @property
    def with_raw_response(self) -> AsyncRepositoryPolicyWithRawResponse:
        return self._with_raw_response


class RepositoryPolicyWithRawResponse(SecuredRawResponse[RawClient, Server, AuthSchemes]):
    def delete_repository_policy(
        self,
        x_amz_target: XAmzTargetAmazonElasticContainerRegistryRepositoryPolicyApiOrStr,
        *,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ApiResult[None, DeleteRepositoryPolicyErrorBody]:
        """Deletes the repository policy associated with the specified repository.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="POST",
            url_template=self._server.default("/#DeleteRepositoryPolicy"),
            headers=[
                param[XAmzTargetAmazonElasticContainerRegistryRepositoryPolicyApiOrStr]("X-Amz-Target", x_amz_target),
                param[UUID]("Idempotency-Key", uuid4()),
            ],
            auth_scheme=self._auth.sigv4,
            decoder=empty_response,
            error_mapper=delete_repository_policy_error_mapper,
            request_options=request_options,
        )

    def get_repository_policy(
        self, x_amz_target: XAmzTargetGetRepositoryPolicyOrStr, *, request_options: RequestOptionsOrDict | None = None
    ) -> ApiResult[None, GetRepositoryPolicyErrorBody]:
        """Retrieves the repository policy for the specified repository.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="POST",
            url_template=self._server.default("/#GetRepositoryPolicy"),
            headers=[
                param[XAmzTargetGetRepositoryPolicyOrStr]("X-Amz-Target", x_amz_target),
                param[UUID]("Idempotency-Key", uuid4()),
            ],
            auth_scheme=self._auth.sigv4,
            decoder=empty_response,
            error_mapper=get_repository_policy_error_mapper,
            request_options=request_options,
        )

    def set_repository_policy(
        self, x_amz_target: XAmzTargetSetRepositoryPolicyOrStr, *, request_options: RequestOptionsOrDict | None = None
    ) -> ApiResult[None, SetRepositoryPolicyErrorBody]:
        """Applies a repository policy to the specified repository to control access permissions. For more information,
        see Amazon ECR Repository policies in the Amazon Elastic Container Registry User Guide.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="POST",
            url_template=self._server.default("/#SetRepositoryPolicy"),
            headers=[
                param[XAmzTargetSetRepositoryPolicyOrStr]("X-Amz-Target", x_amz_target),
                param[UUID]("Idempotency-Key", uuid4()),
            ],
            auth_scheme=self._auth.sigv4,
            decoder=empty_response,
            error_mapper=set_repository_policy_error_mapper,
            request_options=request_options,
        )


class AsyncRepositoryPolicyWithRawResponse(SecuredRawResponse[AsyncRawClient, Server, AsyncAuthSchemes]):
    async def delete_repository_policy(
        self,
        x_amz_target: XAmzTargetAmazonElasticContainerRegistryRepositoryPolicyApiOrStr,
        *,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[None, DeleteRepositoryPolicyErrorBody]:
        """Deletes the repository policy associated with the specified repository.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="POST",
            url_template=self._server.default("/#DeleteRepositoryPolicy"),
            headers=[
                param[XAmzTargetAmazonElasticContainerRegistryRepositoryPolicyApiOrStr]("X-Amz-Target", x_amz_target),
                param[UUID]("Idempotency-Key", uuid4()),
            ],
            auth_scheme=self._auth.sigv4,
            decoder=async_empty_response,
            error_mapper=delete_repository_policy_error_mapper,
            request_options=request_options,
        )

    async def get_repository_policy(
        self,
        x_amz_target: XAmzTargetGetRepositoryPolicyOrStr,
        *,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[None, GetRepositoryPolicyErrorBody]:
        """Retrieves the repository policy for the specified repository.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="POST",
            url_template=self._server.default("/#GetRepositoryPolicy"),
            headers=[
                param[XAmzTargetGetRepositoryPolicyOrStr]("X-Amz-Target", x_amz_target),
                param[UUID]("Idempotency-Key", uuid4()),
            ],
            auth_scheme=self._auth.sigv4,
            decoder=async_empty_response,
            error_mapper=get_repository_policy_error_mapper,
            request_options=request_options,
        )

    async def set_repository_policy(
        self,
        x_amz_target: XAmzTargetSetRepositoryPolicyOrStr,
        *,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[None, SetRepositoryPolicyErrorBody]:
        """Applies a repository policy to the specified repository to control access permissions. For more information,
        see Amazon ECR Repository policies in the Amazon Elastic Container Registry User Guide.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="POST",
            url_template=self._server.default("/#SetRepositoryPolicy"),
            headers=[
                param[XAmzTargetSetRepositoryPolicyOrStr]("X-Amz-Target", x_amz_target),
                param[UUID]("Idempotency-Key", uuid4()),
            ],
            auth_scheme=self._auth.sigv4,
            decoder=async_empty_response,
            error_mapper=set_repository_policy_error_mapper,
            request_options=request_options,
        )
