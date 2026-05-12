# Production Readiness

## Async And Statelessness

- Use `async` / `await` for all I/O.
- Do not call synchronous blocking operations from async contexts.
- Keep service components stateless.
- Persist runtime state through external storage.

## Task State Machine

- Model async tasks as `pending -> running -> success / failed / cancelled`.
- Do not skip intermediate states.
- Record each state transition with timestamp and reason.
- Read task timeout thresholds from `.env`.
- Mark timed-out tasks as `failed`.

## Error Handling And Retries

- Add retry handling for every external dependency call.
- Read retry count and interval from `.env`.
- Set an explicit retry upper bound.
- Fail fast and raise after the retry budget is exhausted.
- Do not implement infinite retries.

## Generated Content Validation

- Validate generated media before marking a task successful.
- Check file existence.
- Check file size is non-zero.
- Check file format is valid.
- Treat validation failures as task failures.
- Do not return unvalidated model outputs to the frontend.

## Cost And Rate Limits

- Read per-task model call limits from `.env`.
- Read concurrent task limits from `.env`.
- Stop or queue requests that exceed configured limits.
- Record token usage for every model call.
- Preserve token records for cost audit.

## Graceful Shutdown

- Listen for termination signals.
- Stop accepting new requests before shutdown.
- Wait for in-flight tasks to finish when possible.
- Log unfinished task IDs on forced exit.

## JSON Repair Fallback

- If model output is expected to be JSON and parsing fails, try `json-repair` first.
- Log the raw payload, repaired payload, and final parse result.
- Fail explicitly if repair still cannot produce valid JSON.

## Anti-Patterns

- Do not skip `pending` or `running` states.
- Do not return model output before validation.
- Do not use infinite retries or implicit backoff loops.
- Do not hide task failure stage inside a generic exception message.
- Do not treat timed-out tasks as still running.

## Minimal Example

- `pending -> running -> success / failed / cancelled`
- `json parse fails -> json-repair -> validate -> return or fail`
