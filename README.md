# oh-my-skills

[中文文档](README_CN.md)

A curated collection of reusable skills for AI coding assistants.

Skills are structured instruction sets that guide AI assistants to follow specific workflows, standards, and guardrails. They work across platforms that support skill-based prompting (Claude Code, OpenAI custom instructions, etc.).

## Usage

Each skill is a self-contained directory under `skills/`. Copy the skill you need into your project or reference it from your AI assistant's configuration.

### Claude Code

Place the skill directory in your project's `.claude/skills/` folder. The assistant will automatically discover and invoke it when relevant.

### OpenAI / Other Platforms

Use the `agents/*.yaml` file inside each skill as a starting point for system prompts or agent configurations.

## Available Skills

| Skill | Description |
|-------|-------------|
| [python-project-guardrails](skills/python-project-guardrails/) | Enforces strict Python project standards: uv-only deps, .env config, typed contracts, structured logging, async I/O, retries, and production-readiness checks. |
| [queryone-design](skills/queryone-design/) | QueryOne design system ("Quiet Neutral Surfaces + Selective Liquid Glass"): dual-theme tokens (Paper/Ink light & Midnight Obsidian/Sapphire dark), editorial serif wordmark, squircle geometry, floating glass chrome, and spring motion rules. |
| [weekly-report](skills/weekly-report/) | Generates a business-oriented project weekly report from recent Git activity. Converts commit history into product progress, delivery status, and retrospective — no code details exposed. |

## Skill Structure

```
skills/<skill-name>/
├── SKILL.md            # Entry point — when/how to use, core rules, checklist
├── agents/             # Platform-specific adapter configs (OpenAI, etc.)
├── references/         # Detailed reference docs linked from SKILL.md
└── scripts/            # Helper scripts (optional)
```

## Contributing

1. Create a new directory under `skills/` with a descriptive kebab-case name.
2. Add a `SKILL.md` as the entry point (follow existing skills as a template).
3. Include platform adapters in `agents/` if applicable.
4. Put detailed docs in `references/`.

## License

MIT
