# oh-my-skills

一个精心整理的 AI 编程助手可复用技能集合。

Skills 是结构化的指令集，用于引导 AI 助手遵循特定的工作流、规范和约束。支持多种平台（Claude Code、OpenAI 等）。

## 使用方式

每个 skill 是 `skills/` 下的独立目录。将所需的 skill 复制到你的项目中，或在 AI 助手配置中引用即可。

### Claude Code

将 skill 目录放入项目的 `.claude/skills/` 文件夹，助手会自动发现并在相关场景中调用。

### OpenAI / 其他平台

使用每个 skill 内的 `agents/*.yaml` 文件作为 system prompt 或 agent 配置的起点。

## 可用 Skills

| Skill | 说明 |
|-------|------|
| [python-project-guardrails](skills/python-project-guardrails/) | 强制执行 Python 项目规范：uv 依赖管理、.env 配置、类型化契约、结构化日志、异步 I/O、重试机制、生产就绪检查。 |
| [queryone-design](skills/queryone-design/) | QueryOne 设计系统（克制中性底面 + 局部液态玻璃）：浅色纸白/炭黑与深色黑曜石/蓝宝石双主题 Token、斜体衬线字标、大曲率圆角、悬浮毛玻璃菜单与弹簧动效规范。 |
| [weekly-report](skills/weekly-report/) | 基于近一周 Git 活动生成业务维度项目周报。将提交记录转化为产品进展、交付状态和复盘总结，不暴露代码细节。 |

## Skill 目录结构

```
skills/<skill-name>/
├── SKILL.md            # 入口 — 使用场景、核心规则、检查清单
├── agents/             # 平台适配配置（OpenAI 等）
├── references/         # SKILL.md 引用的详细参考文档
└── scripts/            # 辅助脚本（可选）
```

## 贡献指南

1. 在 `skills/` 下创建新目录，使用 kebab-case 命名。
2. 添加 `SKILL.md` 作为入口（参考已有 skill 的格式）。
3. 如适用，在 `agents/` 中添加平台适配配置。
4. 将详细文档放入 `references/`。

## 许可证

MIT
