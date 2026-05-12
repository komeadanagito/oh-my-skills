# Logging And Observability

## Baseline Rules

- Use `logging`, not `print`, except in the main entry file.
- Create a dedicated module logger in every module.
- Do not use the root logger.
- Never swallow exceptions with empty `except` blocks.
- Log full exceptions or re-raise them.

## Structured Output

- Emit structured JSON logs in production.
- Include `timestamp`, `level`, `module`, `function`, `line`, `trace_id`, `duration_ms`, `message`, and `extra` in every production log event.
- Pass contextual data through `extra`.
- Do not build log context through string concatenation.
- Keep internal field names consistent; prefer `snake_case` unless the project already has a stable API contract.

## Trace And Categories

- Preserve one `trace_id` across the full request chain.
- Reuse inbound request IDs when available; otherwise generate one at the entry point.
- Return the trace to callers through a response header such as `X-Trace-Id`.
- Keep category set small; use `audit`, `provider`, `callback`, `error`, and `system` unless the project needs fewer.

## Level Semantics

- Use `DEBUG` for development-only variable tracing, function entry and exit, and intermediate state.
- Use `INFO` for business milestones such as startup, request completion, task completion, and state changes.
- Use `WARNING` for self-healing abnormal states such as fallback, retry, slow operations, or missing optional data with defaults.
- Use `ERROR` for errors that need human attention but do not stop the process.
- Use `CRITICAL` for fatal errors where the process cannot continue.

## Duration Logging

- Record duration for every operation.
- Read duration thresholds from `.env`.
- Escalate slow operations to `WARNING`.
- Escalate operations slower than 3x the threshold to `ERROR`.
- Track the right duration for the step: queue wait, execution, external call, callback, and end-to-end total.

## API Logs

- Log at least one completion event for every HTTP request.
- Include `method`, `path`, `query`, `statusCode`, `duration_ms`, and `clientIp`.
- Avoid logging full request or response bodies unless the data is already safe and small.
- If the request fails, keep the exception stack and the relevant request identifiers.

## Async Task Logs

- Persist `trace_id` with the task record at enqueue time.
- Do not regenerate trace in the worker.
- Log task creation, task start, success, failure, and callback status.
- Include `task_id`, `operation`, `business_type`, `queue_wait_ms`, `execution_duration_ms`, `total_duration_ms`, and callback timing where relevant.
- Make the failure stage explicit; do not only say "task failed".

## External And Model Calls

- Log external service calls separately from core business logs.
- Include `provider`, `endpoint`, `modelName` where relevant, `attempt`, `maxAttempts`, `timeout_seconds`, and `providerRequestId` when available.
- Record a compact `inputSummary` and `outputSummary` for model calls.
- Log response status, parse status, and token or resource usage when applicable.
- Never log secrets, authorization headers, cookies, API keys, or large raw payloads.

## Retry And Callback Logs

- Log retry attempts explicitly with the next retry time or reason when useful.
- Use `WARNING` for recoverable retryable failures.
- Use `ERROR` when retries are exhausted or manual intervention is needed.
- For callbacks, log success, failure, retry, and final failure separately.

## LLM And Agent Calls

- Log the system prompt, user prompt, and model parameters before every LLM call when the prompts are safe to store.
- Log response content, token usage, and duration after every LLM call.
- Log error type and retry count on failure.
- Log each agent round separately.
- Record each tool name, tool input, and tool output independently.
- Do not merge or truncate multi-round agent logs.

## Anti-Patterns

- Do not rely on plain text logs for production observability.
- Do not omit `trace_id` from request, task, provider, or callback logs.
- Do not log secrets, tokens, cookies, or large raw payloads.
- Do not use one log file for everything if the project already separates audit, provider, callback, and error traffic.
- Do not turn recoverable retries into `ERROR` by default.

## Minimal Example

```json
{
  "timestamp": "2026-05-09T01:23:45.678Z",
  "level": "INFO",
  "trace_id": "req_abc123",
  "message": "task completed",
  "duration_ms": 100.5,
  "extra": {
    "category": "audit",
    "task_id": "task_xxx",
    "operation": "video_generate",
    "status": "success"
  }
}
```
