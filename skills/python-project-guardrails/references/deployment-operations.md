# Deployment Operations

## Deployment Goals

- Make deployment repeatable.
- Make rollback explicit and fast.
- Verify the new runtime before traffic switch.
- Keep project-specific paths, service names, ports, and entry points in variables.

## Required Variables

- Define `APP_DIR`, `VENV_DIR`, service names, entry points, ports, `ENV_FILE`, nginx site path, Redis address, health URL, and drain URL before writing scripts.
- Do not hardcode project names or machine-specific paths in service files or deployment scripts.
- Keep environment differences in `.env` or deployment variables.

## First Deployment

- Install runtime dependencies such as Python, `uv`, Redis, nginx, and systemd.
- Create the project directory, fetch code, prepare `.env`, verify Redis, and check port availability.
- Install dependencies with `uv sync --no-dev`.
- Use one systemd service per process, such as API and worker.
- Service files should set `WorkingDirectory`, load `EnvironmentFile`, log to journal, and use `Restart=always`.

## Deployment Flow

1. Pull or ship code.
2. Install dependencies.
3. Start the new instance.
4. Run health checks.
5. Switch traffic.
6. Drain the old instance.
7. Stop the old instance after in-flight work completes.

Prefer this sequence over direct restart when the app has async tasks, long-running work, or external callbacks.

## Operational Endpoints

- Provide `GET /internal/status` for queue backlog, in-flight tasks, and drain status.
- Provide `POST /internal/drain` so old workers stop taking new tasks.
- Provide a health endpoint that proves the API can accept traffic and key dependencies are reachable.
- Without status and drain endpoints, deployment cannot reliably wait for old work to finish.

## Blue-Green Deployment

- Run two versions, such as A and B, with traffic pointing to only one version at a time.
- Start and verify the inactive version before switching nginx traffic.
- After switching, drain the old worker and wait for active tasks to finish.
- Stop the old instance only after it is no longer processing work.

## Health Checks

- Confirm systemd services are active.
- Confirm the HTTP health endpoint responds successfully.
- Confirm Redis or required external runtime dependencies are reachable.
- Check recent journal logs for startup errors.

## Rollback

- Switch nginx traffic back to the previous port.
- Start or keep the previous instance running.
- Clear any drain flag for the restored instance.
- Stop the failed new instance after traffic has moved away.

## Single-Instance Deployment

- Single-instance restart is acceptable only when downtime is acceptable and there are no long-running tasks that need draining.
- The minimal sequence is code update, `uv sync --no-dev`, and service restart.
- After restart, verify service health, business endpoints, worker consumption, and logs.

## Deployment Checklist

- `.env` is configured.
- Redis or required external services are reachable.
- Ports are available.
- systemd service files are installed and enabled.
- nginx config is valid and reloadable.
- Health checks pass after deployment.
- Workers can consume tasks.
- Logs show no obvious errors.
- Rollback steps have been tested or are documented.

## Reusable Assets

- Keep deployment install scripts, blue-green switch scripts, systemd service templates, production startup config, and deployment docs under version control.
- When migrating the pattern to another project, update paths, service names, ports, entry points, environment variable names, nginx site paths, Redis prefixes, health endpoints, drain endpoints, and log directories.

## Anti-Patterns

- Do not hardcode environment-specific paths or ports into scripts.
- Do not deploy without a health check.
- Do not switch traffic before verifying the new instance.
- Do not stop the old instance before the new one is healthy.
- Do not treat rollback as an ad hoc manual fix.

## Minimal Example

1. `uv sync --no-dev`
2. start new service
3. verify health
4. switch traffic
5. drain old worker
6. stop old instance
