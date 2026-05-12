# Contract And Config

## Dependency And Environment

- Use `uv` as the only package manager.
- Add dependencies only with `uv add <package>`.
- Do not use `uv pip install`, `pip install`, or equivalent shortcuts.
- Do not edit `pyproject.toml` manually.
- Allow manual `pyproject.toml` changes only for private mirrors or non-standard dependency groups such as `pytorch-cuda`.
- Target Python 3.10 by default. Use a newer runtime only when the feature strictly requires it.

## Configuration And Paths

- Store every configuration value in `.env`, including model names, API keys, URLs, ports, limits, retries, thresholds, and timeouts.
- Do not hardcode configuration values in code.
- Use relative paths or `pathlib`-based runtime resolution.
- Do not use absolute paths in implementation code.

## Contract-First Design

- Define the interface, protocol, dataclass, or Pydantic model before implementation.
- Document field semantics and boundary conditions before writing business logic.
- Pass data between modules only through explicit APIs or dependency injection.
- Do not rely on globals or implicit ambient state.

## Missing Functionality

- Do not hide unfinished work with empty functions, `pass`, or fake return values.
- Raise `NotImplementedError("reason and expected implementation version")` for missing functionality.
- Add `TODO: [description] [prerequisite]` comments for deferred work.

## Code Quality

- Give every public interface full type annotations.
- Keep code compatible with `pyright` strict mode.
- Keep `ruff check` clean.
- Do not use `# noqa` unless the exception is explicitly justified.
- Prefer single-responsibility units.
- Write comments that explain why, not what.

