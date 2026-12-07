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
from ..errors.list_replication_backfills_error import (
    ListReplicationBackfillsErrorBody,
    list_replication_backfills_error_mapper,
)
from ..errors.start_replication_backfill_error import (
    StartReplicationBackfillErrorBody,
    start_replication_backfill_error_mapper,
)
from ..errors.stop_replication_backfill_error import (
    StopReplicationBackfillErrorBody,
    stop_replication_backfill_error_mapper,
)
from ..models.enums.x_amz_target_amazon_elastic_container_registry_replication_backfill_api import (
    XAmzTargetAmazonElasticContainerRegistryReplicationBackfillApiOrStr,
)
from ..models.enums.x_amz_target_start_replication_backfill import XAmzTargetStartReplicationBackfillOrStr
from ..models.enums.x_amz_target_stop_replication_backfill import XAmzTargetStopReplicationBackfillOrStr
from ..server.server import Server


class ReplicationBackfill:
    def __init__(self, client: RawClient, server: Server, auth: AuthSchemes) -> None:
        self._with_raw_response = ReplicationBackfillWithRawResponse(client, server, auth)

    def list_replication_backfills(
        self,
        x_amz_target: XAmzTargetAmazonElasticContainerRegistryReplicationBackfillApiOrStr,
        *,
        request_options: RequestOptionsOrDict | None = None,
    ) -> None:
        """Lists the replication backfills for a registry, including their status and progress. Replication backfills
        that have reached a terminal status are retained for 90 days after they end, after which they are no longer
        returned.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: InvalidParameterException; ValidationException ServerException ``error`` is ``RawError``."""
        return unwrap(self._with_raw_response.list_replication_backfills(x_amz_target, request_options=request_options))

    def start_replication_backfill(
        self,
        x_amz_target: XAmzTargetStartReplicationBackfillOrStr,
        *,
        request_options: RequestOptionsOrDict | None = None,
    ) -> None:
        """Starts a replication backfill for a registry. A replication backfill replicates a registry's existing images
        that match its replication configuration to the specified destination. Use the
        DescribeReplicationBackfillResults operation to monitor the progress of a replication backfill, and to retrieve
        its per-image results after it reaches a terminal status. The destination must already be configured in the
        registry's replication configuration. Only one replication backfill can be in progress for a given destination
        Region at a time. Starting a replication backfill for a destination Region that already has one in progress
        fails with a ReplicationBackfillInProgressException. In addition, a registry can have at most 10 replication
        backfills in progress at once. Starting a replication backfill that would exceed this limit fails with a
        LimitExceededException.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: InvalidParameterException; LimitExceededException; ReplicationBackfillInProgressException;
                ValidationException ServerException ``error`` is ``RawError``."""
        return unwrap(self._with_raw_response.start_replication_backfill(x_amz_target, request_options=request_options))

    def stop_replication_backfill(
        self,
        x_amz_target: XAmzTargetStopReplicationBackfillOrStr,
        *,
        request_options: RequestOptionsOrDict | None = None,
    ) -> None:
        """Stops an in progress replication backfill for a registry. The backfill to stop is identified by the
        replicationBackfillId returned by the StartReplicationBackfill operation. Images that have already been
        replicated are not affected, and replications that are already in progress continue to completion.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: InvalidParameterException; ReplicationBackfillInvalidStatusException;
                ReplicationBackfillNotFoundException; ValidationException ServerException ``error`` is ``RawError``."""
        return unwrap(self._with_raw_response.stop_replication_backfill(x_amz_target, request_options=request_options))

    @property
    def with_raw_response(self) -> ReplicationBackfillWithRawResponse:
        return self._with_raw_response


class AsyncReplicationBackfill:
    def __init__(self, client: AsyncRawClient, server: Server, auth: AsyncAuthSchemes) -> None:
        self._with_raw_response = AsyncReplicationBackfillWithRawResponse(client, server, auth)

    async def list_replication_backfills(
        self,
        x_amz_target: XAmzTargetAmazonElasticContainerRegistryReplicationBackfillApiOrStr,
        *,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> None:
        """Lists the replication backfills for a registry, including their status and progress. Replication backfills
        that have reached a terminal status are retained for 90 days after they end, after which they are no longer
        returned.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: InvalidParameterException; ValidationException ServerException ``error`` is ``RawError``."""
        return unwrap(
            await self._with_raw_response.list_replication_backfills(x_amz_target, request_options=request_options)
        )

    async def start_replication_backfill(
        self,
        x_amz_target: XAmzTargetStartReplicationBackfillOrStr,
        *,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> None:
        """Starts a replication backfill for a registry. A replication backfill replicates a registry's existing images
        that match its replication configuration to the specified destination. Use the
        DescribeReplicationBackfillResults operation to monitor the progress of a replication backfill, and to retrieve
        its per-image results after it reaches a terminal status. The destination must already be configured in the
        registry's replication configuration. Only one replication backfill can be in progress for a given destination
        Region at a time. Starting a replication backfill for a destination Region that already has one in progress
        fails with a ReplicationBackfillInProgressException. In addition, a registry can have at most 10 replication
        backfills in progress at once. Starting a replication backfill that would exceed this limit fails with a
        LimitExceededException.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: InvalidParameterException; LimitExceededException; ReplicationBackfillInProgressException;
                ValidationException ServerException ``error`` is ``RawError``."""
        return unwrap(
            await self._with_raw_response.start_replication_backfill(x_amz_target, request_options=request_options)
        )

    async def stop_replication_backfill(
        self,
        x_amz_target: XAmzTargetStopReplicationBackfillOrStr,
        *,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> None:
        """Stops an in progress replication backfill for a registry. The backfill to stop is identified by the
        replicationBackfillId returned by the StartReplicationBackfill operation. Images that have already been
        replicated are not affected, and replications that are already in progress continue to completion.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: InvalidParameterException; ReplicationBackfillInvalidStatusException;
                ReplicationBackfillNotFoundException; ValidationException ServerException ``error`` is ``RawError``."""
        return unwrap(
            await self._with_raw_response.stop_replication_backfill(x_amz_target, request_options=request_options)
        )

    @property
    def with_raw_response(self) -> AsyncReplicationBackfillWithRawResponse:
        return self._with_raw_response


class ReplicationBackfillWithRawResponse(SecuredRawResponse[RawClient, Server, AuthSchemes]):
    def list_replication_backfills(
        self,
        x_amz_target: XAmzTargetAmazonElasticContainerRegistryReplicationBackfillApiOrStr,
        *,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ApiResult[None, ListReplicationBackfillsErrorBody]:
        """Lists the replication backfills for a registry, including their status and progress. Replication backfills
        that have reached a terminal status are retained for 90 days after they end, after which they are no longer
        returned.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="POST",
            url_template=self._server.default("/#ListReplicationBackfills"),
            headers=[
                param[XAmzTargetAmazonElasticContainerRegistryReplicationBackfillApiOrStr](
                    "X-Amz-Target", x_amz_target
                ),
                param[UUID]("Idempotency-Key", uuid4()),
            ],
            auth_scheme=self._auth.sigv4,
            decoder=empty_response,
            error_mapper=list_replication_backfills_error_mapper,
            request_options=request_options,
        )

    def start_replication_backfill(
        self,
        x_amz_target: XAmzTargetStartReplicationBackfillOrStr,
        *,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ApiResult[None, StartReplicationBackfillErrorBody]:
        """Starts a replication backfill for a registry. A replication backfill replicates a registry's existing images
        that match its replication configuration to the specified destination. Use the
        DescribeReplicationBackfillResults operation to monitor the progress of a replication backfill, and to retrieve
        its per-image results after it reaches a terminal status. The destination must already be configured in the
        registry's replication configuration. Only one replication backfill can be in progress for a given destination
        Region at a time. Starting a replication backfill for a destination Region that already has one in progress
        fails with a ReplicationBackfillInProgressException. In addition, a registry can have at most 10 replication
        backfills in progress at once. Starting a replication backfill that would exceed this limit fails with a
        LimitExceededException.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="POST",
            url_template=self._server.default("/#StartReplicationBackfill"),
            headers=[
                param[XAmzTargetStartReplicationBackfillOrStr]("X-Amz-Target", x_amz_target),
                param[UUID]("Idempotency-Key", uuid4()),
            ],
            auth_scheme=self._auth.sigv4,
            decoder=empty_response,
            error_mapper=start_replication_backfill_error_mapper,
            request_options=request_options,
        )

    def stop_replication_backfill(
        self,
        x_amz_target: XAmzTargetStopReplicationBackfillOrStr,
        *,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ApiResult[None, StopReplicationBackfillErrorBody]:
        """Stops an in progress replication backfill for a registry. The backfill to stop is identified by the
        replicationBackfillId returned by the StartReplicationBackfill operation. Images that have already been
        replicated are not affected, and replications that are already in progress continue to completion.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="POST",
            url_template=self._server.default("/#StopReplicationBackfill"),
            headers=[
                param[XAmzTargetStopReplicationBackfillOrStr]("X-Amz-Target", x_amz_target),
                param[UUID]("Idempotency-Key", uuid4()),
            ],
            auth_scheme=self._auth.sigv4,
            decoder=empty_response,
            error_mapper=stop_replication_backfill_error_mapper,
            request_options=request_options,
        )


class AsyncReplicationBackfillWithRawResponse(SecuredRawResponse[AsyncRawClient, Server, AsyncAuthSchemes]):
    async def list_replication_backfills(
        self,
        x_amz_target: XAmzTargetAmazonElasticContainerRegistryReplicationBackfillApiOrStr,
        *,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[None, ListReplicationBackfillsErrorBody]:
        """Lists the replication backfills for a registry, including their status and progress. Replication backfills
        that have reached a terminal status are retained for 90 days after they end, after which they are no longer
        returned.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="POST",
            url_template=self._server.default("/#ListReplicationBackfills"),
            headers=[
                param[XAmzTargetAmazonElasticContainerRegistryReplicationBackfillApiOrStr](
                    "X-Amz-Target", x_amz_target
                ),
                param[UUID]("Idempotency-Key", uuid4()),
            ],
            auth_scheme=self._auth.sigv4,
            decoder=async_empty_response,
            error_mapper=list_replication_backfills_error_mapper,
            request_options=request_options,
        )

    async def start_replication_backfill(
        self,
        x_amz_target: XAmzTargetStartReplicationBackfillOrStr,
        *,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[None, StartReplicationBackfillErrorBody]:
        """Starts a replication backfill for a registry. A replication backfill replicates a registry's existing images
        that match its replication configuration to the specified destination. Use the
        DescribeReplicationBackfillResults operation to monitor the progress of a replication backfill, and to retrieve
        its per-image results after it reaches a terminal status. The destination must already be configured in the
        registry's replication configuration. Only one replication backfill can be in progress for a given destination
        Region at a time. Starting a replication backfill for a destination Region that already has one in progress
        fails with a ReplicationBackfillInProgressException. In addition, a registry can have at most 10 replication
        backfills in progress at once. Starting a replication backfill that would exceed this limit fails with a
        LimitExceededException.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="POST",
            url_template=self._server.default("/#StartReplicationBackfill"),
            headers=[
                param[XAmzTargetStartReplicationBackfillOrStr]("X-Amz-Target", x_amz_target),
                param[UUID]("Idempotency-Key", uuid4()),
            ],
            auth_scheme=self._auth.sigv4,
            decoder=async_empty_response,
            error_mapper=start_replication_backfill_error_mapper,
            request_options=request_options,
        )

    async def stop_replication_backfill(
        self,
        x_amz_target: XAmzTargetStopReplicationBackfillOrStr,
        *,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[None, StopReplicationBackfillErrorBody]:
        """Stops an in progress replication backfill for a registry. The backfill to stop is identified by the
        replicationBackfillId returned by the StartReplicationBackfill operation. Images that have already been
        replicated are not affected, and replications that are already in progress continue to completion.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="POST",
            url_template=self._server.default("/#StopReplicationBackfill"),
            headers=[
                param[XAmzTargetStopReplicationBackfillOrStr]("X-Amz-Target", x_amz_target),
                param[UUID]("Idempotency-Key", uuid4()),
            ],
            auth_scheme=self._auth.sigv4,
            decoder=async_empty_response,
            error_mapper=stop_replication_backfill_error_mapper,
            request_options=request_options,
        )
