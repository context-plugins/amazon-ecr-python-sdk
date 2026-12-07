from __future__ import annotations

import os
from collections.abc import Callable, Sequence
from functools import cached_property
from types import TracebackType

from typing_extensions import Self

from .apis.amazon_ecr_amazon_elastic_container_registry_ecr_api import AmazonEcrAmazonElasticContainerRegistryEcrApi
from .apis.lifecycle_policy import LifecyclePolicy
from .apis.operations import Operations
from .apis.pull_through_cache_rule_api import PullThroughCacheRuleApi
from .apis.pull_time_update_exclusion import PullTimeUpdateExclusion
from .apis.registry_policy import RegistryPolicy
from .apis.replication_backfill import ReplicationBackfill
from .apis.repository_creation_template_api import RepositoryCreationTemplateApi
from .apis.repository_policy import RepositoryPolicy
from .apis.signing_configuration_api import SigningConfigurationApi
from .auth import AuthSchemes
from .base_client import DEFAULT_TIMEOUT, BaseAmazonEcrClient
from .core import (
    OPERATING_SYSTEM,
    PYTHON_RUNTIME,
    ApiKeyHeaderScheme,
    HttpClient,
    Httpx2Client,
    LoggingOptionsOrDict,
    RawClient,
    RetryOptionsOrDict,
    SdkHook,
    SdkHooksDict,
    UnconfiguredAuthScheme,
    param,
)
from .server.server_config import ServerConfigOrDict


class AmazonEcrClient(BaseAmazonEcrClient[RawClient]):
    def __init__(
        self,
        *,
        server_config: ServerConfigOrDict | None = None,
        timeout: float = DEFAULT_TIMEOUT,
        retry_options: int | RetryOptionsOrDict | None = None,
        logging_options: LoggingOptionsOrDict | None = None,
        hooks: Sequence[SdkHook] | SdkHooksDict | None = None,
        custom_http_client: HttpClient | None = None,
        sigv4: str | Callable[[], str] | None = None,
    ) -> None:
        super().__init__(
            server_config=server_config, timeout=timeout, retry_options=retry_options, logging_options=logging_options
        )
        self._raw_client = RawClient(
            http_client=custom_http_client if custom_http_client is not None else Httpx2Client(timeout=timeout),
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
        self._auth = AuthSchemes(
            sigv4=ApiKeyHeaderScheme("Authorization", sigv4) if sigv4 is not None else UnconfiguredAuthScheme("sigv4")
        )

    @cached_property
    def amazon_ecr_amazon_elastic_container_registry_ecr_api(self) -> AmazonEcrAmazonElasticContainerRegistryEcrApi:
        return AmazonEcrAmazonElasticContainerRegistryEcrApi(self._raw_client, self._server, self._auth)

    @cached_property
    def lifecycle_policy(self) -> LifecyclePolicy:
        return LifecyclePolicy(self._raw_client, self._server, self._auth)

    @cached_property
    def operations(self) -> Operations:
        return Operations(self._raw_client, self._server, self._auth)

    @cached_property
    def pull_through_cache_rule_api(self) -> PullThroughCacheRuleApi:
        return PullThroughCacheRuleApi(self._raw_client, self._server, self._auth)

    @cached_property
    def pull_time_update_exclusion(self) -> PullTimeUpdateExclusion:
        return PullTimeUpdateExclusion(self._raw_client, self._server, self._auth)

    @cached_property
    def registry_policy(self) -> RegistryPolicy:
        return RegistryPolicy(self._raw_client, self._server, self._auth)

    @cached_property
    def replication_backfill(self) -> ReplicationBackfill:
        return ReplicationBackfill(self._raw_client, self._server, self._auth)

    @cached_property
    def repository_creation_template_api(self) -> RepositoryCreationTemplateApi:
        return RepositoryCreationTemplateApi(self._raw_client, self._server, self._auth)

    @cached_property
    def repository_policy(self) -> RepositoryPolicy:
        return RepositoryPolicy(self._raw_client, self._server, self._auth)

    @cached_property
    def signing_configuration_api(self) -> SigningConfigurationApi:
        return SigningConfigurationApi(self._raw_client, self._server, self._auth)

    def close(self) -> None:
        self._raw_client.http_client.close()

    def __enter__(self) -> Self:
        return self

    def __exit__(
        self, exc_type: type[BaseException] | None, exc: BaseException | None, exc_tb: TracebackType | None
    ) -> None:
        self.close()


Client = AmazonEcrClient
