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
from ..errors.deregister_pull_time_update_exclusion_error import (
    DeregisterPullTimeUpdateExclusionErrorBody,
    deregister_pull_time_update_exclusion_error_mapper,
)
from ..errors.list_pull_time_update_exclusions_error import (
    ListPullTimeUpdateExclusionsErrorBody,
    list_pull_time_update_exclusions_error_mapper,
)
from ..errors.register_pull_time_update_exclusion_error import (
    RegisterPullTimeUpdateExclusionErrorBody,
    register_pull_time_update_exclusion_error_mapper,
)
from ..models.enums.x_amz_target_amazon_elastic_container_registry_pull_time_update_exclusion_api import (
    XAmzTargetAmazonElasticContainerRegistryPullTimeUpdateExclusionApiOrStr,
)
from ..models.enums.x_amz_target_list_pull_time_update_exclusions import XAmzTargetListPullTimeUpdateExclusionsOrStr
from ..models.enums.x_amz_target_register_pull_time_update_exclusion import (
    XAmzTargetRegisterPullTimeUpdateExclusionOrStr,
)
from ..server.server import Server


class PullTimeUpdateExclusion:
    def __init__(self, client: RawClient, server: Server, auth: AuthSchemes) -> None:
        self._with_raw_response = PullTimeUpdateExclusionWithRawResponse(client, server, auth)

    def deregister_pull_time_update_exclusion(
        self,
        x_amz_target: XAmzTargetAmazonElasticContainerRegistryPullTimeUpdateExclusionApiOrStr,
        *,
        request_options: RequestOptionsOrDict | None = None,
    ) -> None:
        """Removes a principal from the pull time update exclusion list for a registry. Once removed, Amazon ECR will
        resume updating the pull time if the specified principal pulls an image.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: ExclusionNotFoundException; InvalidParameterException; LimitExceededException; ValidationException
                ServerException ``error`` is ``RawError``."""
        return unwrap(
            self._with_raw_response.deregister_pull_time_update_exclusion(x_amz_target, request_options=request_options)
        )

    def list_pull_time_update_exclusions(
        self,
        x_amz_target: XAmzTargetListPullTimeUpdateExclusionsOrStr,
        *,
        request_options: RequestOptionsOrDict | None = None,
    ) -> None:
        """Lists the IAM principals that are excluded from having their image pull times recorded.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: InvalidParameterException; LimitExceededException; ValidationException ServerException ``error``
                is ``RawError``."""
        return unwrap(
            self._with_raw_response.list_pull_time_update_exclusions(x_amz_target, request_options=request_options)
        )

    def register_pull_time_update_exclusion(
        self,
        x_amz_target: XAmzTargetRegisterPullTimeUpdateExclusionOrStr,
        *,
        request_options: RequestOptionsOrDict | None = None,
    ) -> None:
        """Adds an IAM principal to the pull time update exclusion list for a registry. Amazon ECR will not record the
        pull time if an excluded principal pulls an image.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: ExclusionAlreadyExistsException; InvalidParameterException; LimitExceededException;
                ValidationException ServerException ``error`` is ``RawError``."""
        return unwrap(
            self._with_raw_response.register_pull_time_update_exclusion(x_amz_target, request_options=request_options)
        )

    @property
    def with_raw_response(self) -> PullTimeUpdateExclusionWithRawResponse:
        return self._with_raw_response


class AsyncPullTimeUpdateExclusion:
    def __init__(self, client: AsyncRawClient, server: Server, auth: AsyncAuthSchemes) -> None:
        self._with_raw_response = AsyncPullTimeUpdateExclusionWithRawResponse(client, server, auth)

    async def deregister_pull_time_update_exclusion(
        self,
        x_amz_target: XAmzTargetAmazonElasticContainerRegistryPullTimeUpdateExclusionApiOrStr,
        *,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> None:
        """Removes a principal from the pull time update exclusion list for a registry. Once removed, Amazon ECR will
        resume updating the pull time if the specified principal pulls an image.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: ExclusionNotFoundException; InvalidParameterException; LimitExceededException; ValidationException
                ServerException ``error`` is ``RawError``."""
        return unwrap(
            await self._with_raw_response.deregister_pull_time_update_exclusion(
                x_amz_target, request_options=request_options
            ),
        )

    async def list_pull_time_update_exclusions(
        self,
        x_amz_target: XAmzTargetListPullTimeUpdateExclusionsOrStr,
        *,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> None:
        """Lists the IAM principals that are excluded from having their image pull times recorded.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: InvalidParameterException; LimitExceededException; ValidationException ServerException ``error``
                is ``RawError``."""
        return unwrap(
            await self._with_raw_response.list_pull_time_update_exclusions(
                x_amz_target, request_options=request_options
            ),
        )

    async def register_pull_time_update_exclusion(
        self,
        x_amz_target: XAmzTargetRegisterPullTimeUpdateExclusionOrStr,
        *,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> None:
        """Adds an IAM principal to the pull time update exclusion list for a registry. Amazon ECR will not record the
        pull time if an excluded principal pulls an image.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: ExclusionAlreadyExistsException; InvalidParameterException; LimitExceededException;
                ValidationException ServerException ``error`` is ``RawError``."""
        return unwrap(
            await self._with_raw_response.register_pull_time_update_exclusion(
                x_amz_target, request_options=request_options
            ),
        )

    @property
    def with_raw_response(self) -> AsyncPullTimeUpdateExclusionWithRawResponse:
        return self._with_raw_response


class PullTimeUpdateExclusionWithRawResponse(SecuredRawResponse[RawClient, Server, AuthSchemes]):
    def deregister_pull_time_update_exclusion(
        self,
        x_amz_target: XAmzTargetAmazonElasticContainerRegistryPullTimeUpdateExclusionApiOrStr,
        *,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ApiResult[None, DeregisterPullTimeUpdateExclusionErrorBody]:
        """Removes a principal from the pull time update exclusion list for a registry. Once removed, Amazon ECR will
        resume updating the pull time if the specified principal pulls an image.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="POST",
            url_template=self._server.default("/#DeregisterPullTimeUpdateExclusion"),
            headers=[
                param[XAmzTargetAmazonElasticContainerRegistryPullTimeUpdateExclusionApiOrStr](
                    "X-Amz-Target", x_amz_target
                ),
                param[UUID]("Idempotency-Key", uuid4()),
            ],
            auth_scheme=self._auth.sigv4,
            decoder=empty_response,
            error_mapper=deregister_pull_time_update_exclusion_error_mapper,
            request_options=request_options,
        )

    def list_pull_time_update_exclusions(
        self,
        x_amz_target: XAmzTargetListPullTimeUpdateExclusionsOrStr,
        *,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ApiResult[None, ListPullTimeUpdateExclusionsErrorBody]:
        """Lists the IAM principals that are excluded from having their image pull times recorded.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="POST",
            url_template=self._server.default("/#ListPullTimeUpdateExclusions"),
            headers=[
                param[XAmzTargetListPullTimeUpdateExclusionsOrStr]("X-Amz-Target", x_amz_target),
                param[UUID]("Idempotency-Key", uuid4()),
            ],
            auth_scheme=self._auth.sigv4,
            decoder=empty_response,
            error_mapper=list_pull_time_update_exclusions_error_mapper,
            request_options=request_options,
        )

    def register_pull_time_update_exclusion(
        self,
        x_amz_target: XAmzTargetRegisterPullTimeUpdateExclusionOrStr,
        *,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ApiResult[None, RegisterPullTimeUpdateExclusionErrorBody]:
        """Adds an IAM principal to the pull time update exclusion list for a registry. Amazon ECR will not record the
        pull time if an excluded principal pulls an image.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="POST",
            url_template=self._server.default("/#RegisterPullTimeUpdateExclusion"),
            headers=[
                param[XAmzTargetRegisterPullTimeUpdateExclusionOrStr]("X-Amz-Target", x_amz_target),
                param[UUID]("Idempotency-Key", uuid4()),
            ],
            auth_scheme=self._auth.sigv4,
            decoder=empty_response,
            error_mapper=register_pull_time_update_exclusion_error_mapper,
            request_options=request_options,
        )


class AsyncPullTimeUpdateExclusionWithRawResponse(SecuredRawResponse[AsyncRawClient, Server, AsyncAuthSchemes]):
    async def deregister_pull_time_update_exclusion(
        self,
        x_amz_target: XAmzTargetAmazonElasticContainerRegistryPullTimeUpdateExclusionApiOrStr,
        *,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[None, DeregisterPullTimeUpdateExclusionErrorBody]:
        """Removes a principal from the pull time update exclusion list for a registry. Once removed, Amazon ECR will
        resume updating the pull time if the specified principal pulls an image.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="POST",
            url_template=self._server.default("/#DeregisterPullTimeUpdateExclusion"),
            headers=[
                param[XAmzTargetAmazonElasticContainerRegistryPullTimeUpdateExclusionApiOrStr](
                    "X-Amz-Target", x_amz_target
                ),
                param[UUID]("Idempotency-Key", uuid4()),
            ],
            auth_scheme=self._auth.sigv4,
            decoder=async_empty_response,
            error_mapper=deregister_pull_time_update_exclusion_error_mapper,
            request_options=request_options,
        )

    async def list_pull_time_update_exclusions(
        self,
        x_amz_target: XAmzTargetListPullTimeUpdateExclusionsOrStr,
        *,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[None, ListPullTimeUpdateExclusionsErrorBody]:
        """Lists the IAM principals that are excluded from having their image pull times recorded.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="POST",
            url_template=self._server.default("/#ListPullTimeUpdateExclusions"),
            headers=[
                param[XAmzTargetListPullTimeUpdateExclusionsOrStr]("X-Amz-Target", x_amz_target),
                param[UUID]("Idempotency-Key", uuid4()),
            ],
            auth_scheme=self._auth.sigv4,
            decoder=async_empty_response,
            error_mapper=list_pull_time_update_exclusions_error_mapper,
            request_options=request_options,
        )

    async def register_pull_time_update_exclusion(
        self,
        x_amz_target: XAmzTargetRegisterPullTimeUpdateExclusionOrStr,
        *,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[None, RegisterPullTimeUpdateExclusionErrorBody]:
        """Adds an IAM principal to the pull time update exclusion list for a registry. Amazon ECR will not record the
        pull time if an excluded principal pulls an image.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="POST",
            url_template=self._server.default("/#RegisterPullTimeUpdateExclusion"),
            headers=[
                param[XAmzTargetRegisterPullTimeUpdateExclusionOrStr]("X-Amz-Target", x_amz_target),
                param[UUID]("Idempotency-Key", uuid4()),
            ],
            auth_scheme=self._auth.sigv4,
            decoder=async_empty_response,
            error_mapper=register_pull_time_update_exclusion_error_mapper,
            request_options=request_options,
        )
