from __future__ import annotations

import os
from collections.abc import Awaitable, Callable, Sequence
from functools import cached_property
from types import TracebackType

from typing_extensions import Self

from .apis.amazon_ecr_amazon_elastic_container_registry_ecr_api import (
    AsyncAmazonEcrAmazonElasticContainerRegistryEcrApi,
)
from .apis.lifecycle_policy import AsyncLifecyclePolicy
from .apis.operations import AsyncOperations
from .apis.pull_through_cache_rule_api import AsyncPullThroughCacheRuleApi
from .apis.pull_time_update_exclusion import AsyncPullTimeUpdateExclusion
from .apis.registry_policy import AsyncRegistryPolicy
from .apis.replication_backfill import AsyncReplicationBackfill
from .apis.repository_creation_template_api import AsyncRepositoryCreationTemplateApi
from .apis.repository_policy import AsyncRepositoryPolicy
from .apis.signing_configuration_api import AsyncSigningConfigurationApi
from .auth import AsyncAuthSchemes
from .base_client import DEFAULT_TIMEOUT, BaseAmazonEcrClient
from .core import (
    OPERATING_SYSTEM,
    PYTHON_RUNTIME,
    AsyncApiKeyHeaderScheme,
    AsyncHttpClient,
    AsyncHttpx2Client,
    AsyncRawClient,
    AsyncSdkHook,
    AsyncSdkHooksDict,
    LoggingOptionsOrDict,
    RetryOptionsOrDict,
    UnconfiguredAuthScheme,
    param,
)
from .server.server_config import ServerConfigOrDict


class AsyncAmazonEcrClient(BaseAmazonEcrClient[AsyncRawClient]):
    def __init__(
        self,
        *,
        server_config: ServerConfigOrDict | None = None,
        timeout: float = DEFAULT_TIMEOUT,
        retry_options: int | RetryOptionsOrDict | None = None,
        logging_options: LoggingOptionsOrDict | None = None,
        hooks: Sequence[AsyncSdkHook] | AsyncSdkHooksDict | None = None,
        custom_async_http_client: AsyncHttpClient | None = None,
        sigv4: str | Callable[[], Awaitable[str]] | None = None,
    ) -> None:
        super().__init__(
            server_config=server_config, timeout=timeout, retry_options=retry_options, logging_options=logging_options
        )
        self._raw_client = AsyncRawClient(
            http_client=(
                custom_async_http_client if custom_async_http_client is not None else AsyncHttpx2Client(timeout=timeout)
            ),
            retry_options=self._retry_options,
            logging_options=self._logging_options,
            hooks=hooks if hooks is not None else [],
            global_headers=[
                param[str]("User-Agent", "AmazonEcrClient/0.1.0 Python"),
                param[str]("X-APIMatic-Lang", "Python"),
                param[str]("X-APIMatic-Package-Version", "0.1.0"),
                param[str]("X-APIMatic-Gen-Version", "4.0.0"),
                param[str]("X-APIMatic-OS", OPERATING_SYSTEM),
                param[str]("X-APIMatic-Runtime", PYTHON_RUNTIME),
            ],
        )
        if sigv4 is None:
            sigv4 = os.environ.get("AMAZON_ECR_SIGV4", "").strip() or None
        self._auth = AsyncAuthSchemes(
            sigv4=(
                AsyncApiKeyHeaderScheme("Authorization", sigv4)
                if sigv4 is not None
                else UnconfiguredAuthScheme("sigv4")
            ),
        )

    @cached_property
    def amazon_ecr_amazon_elastic_container_registry_ecr_api(
        self
    ) -> AsyncAmazonEcrAmazonElasticContainerRegistryEcrApi:
        return AsyncAmazonEcrAmazonElasticContainerRegistryEcrApi(self._raw_client, self._server, self._auth)

    @cached_property
    def lifecycle_policy(self) -> AsyncLifecyclePolicy:
        return AsyncLifecyclePolicy(self._raw_client, self._server, self._auth)

    @cached_property
    def operations(self) -> AsyncOperations:
        return AsyncOperations(self._raw_client, self._server, self._auth)

    @cached_property
    def pull_through_cache_rule_api(self) -> AsyncPullThroughCacheRuleApi:
        return AsyncPullThroughCacheRuleApi(self._raw_client, self._server, self._auth)

    @cached_property
    def pull_time_update_exclusion(self) -> AsyncPullTimeUpdateExclusion:
        return AsyncPullTimeUpdateExclusion(self._raw_client, self._server, self._auth)

    @cached_property
    def registry_policy(self) -> AsyncRegistryPolicy:
        return AsyncRegistryPolicy(self._raw_client, self._server, self._auth)

    @cached_property
    def replication_backfill(self) -> AsyncReplicationBackfill:
        return AsyncReplicationBackfill(self._raw_client, self._server, self._auth)

    @cached_property
    def repository_creation_template_api(self) -> AsyncRepositoryCreationTemplateApi:
        return AsyncRepositoryCreationTemplateApi(self._raw_client, self._server, self._auth)

    @cached_property
    def repository_policy(self) -> AsyncRepositoryPolicy:
        return AsyncRepositoryPolicy(self._raw_client, self._server, self._auth)

    @cached_property
    def signing_configuration_api(self) -> AsyncSigningConfigurationApi:
        return AsyncSigningConfigurationApi(self._raw_client, self._server, self._auth)

    async def aclose(self) -> None:
        await self._raw_client.http_client.aclose()

    async def __aenter__(self) -> Self:
        return self

    async def __aexit__(
        self, exc_type: type[BaseException] | None, exc: BaseException | None, exc_tb: TracebackType | None
    ) -> None:
        await self.aclose()


AsyncClient = AsyncAmazonEcrClient
