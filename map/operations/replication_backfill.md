<!-- Generated file — do not edit; regenerated with the SDK. -->

# ReplicationBackfill — operations

Accessor: `client.replication_backfill` · Source: `amazon_ecr/apis/replication_backfill.py` · 3 operations

Each `###` block is one operation and assumes `sdk-map.md` is loaded: blocks omit what its invariants table covers and are otherwise self-contained, so chunk at block level. Signatures are the sync parsed spelling; the async and raw spellings take the same parameter names, the async ones typing `request_options` as `AsyncRequestOptionsOrDict` (see sdk-map.md). **Type sources** names the module declaring each type an operation mentions, so resolving a body, return or error payload is a lookup rather than a search; the runtime types `RawError` and `ApiResult` are excluded.

### client.replication_backfill.list_replication_backfills

- **Route**: `POST /#ListReplicationBackfills`
- **Auth**: `sigv4`
- **Server**: `default`
- **Signature**: `def list_replication_backfills(x_amz_target: XAmzTargetAmazonElasticContainerRegistryReplicationBackfillApiOrStr, *, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `x_amz_target`
- **Params**: `x_amz_target` — header `X-Amz-Target`
- **Returns (parsed)**: `None`
- **Returns (raw)**: `ApiResult[None, ListReplicationBackfillsErrorBody]`
- **Error**: `ListReplicationBackfillsErrorBody` — **Case A (typed)**
- **Error arms**: `RawError` [400, 500, anything unmapped]

| Type | Source |
| --- | --- |
| `XAmzTargetAmazonElasticContainerRegistryReplicationBackfillApiOrStr` | `amazon_ecr/models/enums/x_amz_target_amazon_elastic_container_registry_replication_backfill_api.py` |
| `ListReplicationBackfillsErrorBody` | `amazon_ecr/errors/list_replication_backfills_error.py` |

### client.replication_backfill.start_replication_backfill

- **Route**: `POST /#StartReplicationBackfill`
- **Auth**: `sigv4`
- **Server**: `default`
- **Signature**: `def start_replication_backfill(x_amz_target: XAmzTargetStartReplicationBackfillOrStr, *, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `x_amz_target`
- **Params**: `x_amz_target` — header `X-Amz-Target`
- **Returns (parsed)**: `None`
- **Returns (raw)**: `ApiResult[None, StartReplicationBackfillErrorBody]`
- **Error**: `StartReplicationBackfillErrorBody` — **Case A (typed)**
- **Error arms**: `RawError` [400, 500, anything unmapped]

| Type | Source |
| --- | --- |
| `XAmzTargetStartReplicationBackfillOrStr` | `amazon_ecr/models/enums/x_amz_target_start_replication_backfill.py` |
| `StartReplicationBackfillErrorBody` | `amazon_ecr/errors/start_replication_backfill_error.py` |

### client.replication_backfill.stop_replication_backfill

- **Route**: `POST /#StopReplicationBackfill`
- **Auth**: `sigv4`
- **Server**: `default`
- **Signature**: `def stop_replication_backfill(x_amz_target: XAmzTargetStopReplicationBackfillOrStr, *, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `x_amz_target`
- **Params**: `x_amz_target` — header `X-Amz-Target`
- **Returns (parsed)**: `None`
- **Returns (raw)**: `ApiResult[None, StopReplicationBackfillErrorBody]`
- **Error**: `StopReplicationBackfillErrorBody` — **Case A (typed)**
- **Error arms**: `RawError` [400, 500, anything unmapped]

| Type | Source |
| --- | --- |
| `XAmzTargetStopReplicationBackfillOrStr` | `amazon_ecr/models/enums/x_amz_target_stop_replication_backfill.py` |
| `StopReplicationBackfillErrorBody` | `amazon_ecr/errors/stop_replication_backfill_error.py` |

