---
name: queryone-design
description: >-
  QueryOne design system and visual language ("Quiet Neutral Surfaces + Selective Liquid Glass").
  Use whenever designing, building, restyling, or reviewing pages, dashboards, modals, menus,
  auth flows, marketing sections, or UI components in the QueryOne style — both inside this
  repository and for standalone web apps or prototypes that should match QueryOne's aesthetic.
---

# QueryOne Design System (`queryone-design`)

QueryOne's visual language pairs **quiet, high-craft neutral surfaces** with **selective frosted liquid glass** reserved strictly for floating and overlay UI. It avoids visual noise, heavy drop shadows, and neon gradients in favor of crisp typography, generous squircle radii, hairline borders, and fluid spring motion.

> **Important (in this repo):** `frontend/src/tokens.css` still holds legacy Bilibili Pink (`#fb7299`) defaults that are intentionally overridden by `frontend/src/styles/workspace-theme.css` (imported after it in `style.css`). Always follow the **QueryOne Quiet Neutral / Midnight Obsidian** system below — never introduce legacy pink accents.

## Core Design Principles

1. **Quiet Neutral Surfaces First**
   - Primary layouts, sidebars, cards, and tables sit on calm, flat neutral surfaces (`#f7f8fa` / `#ffffff` in light mode; `#0a0a0a` / `#141414` in dark mode) separated by crisp `1px` hairline borders.
   - Cards have **zero or whisper-light shadows at rest**; elevation appears subtly on hover (`translateY(-2px)` to `-3px`) or on floating layers.
2. **Selective Liquid Glass (Floating UI Only)**
   - Reserve `backdrop-filter: blur(14px–18px) saturate(125%–165%)` + specular top-edge `inset 0 1px 0` rim highlights **exclusively** for floating chrome: sticky headers, floating pill tab bars, dropdown portals, date pickers, modals, and toasts.
   - Blur belongs to the backdrop only — never apply opacity fade or filter effects to menu text.
3. **Ink-Black Light Mode · Pure Monochrome Carbon Dark Mode**
   - **Light mode** (`data-theme="pink-light"`): primary actions are solid deep charcoal ink (`#252d39` in workspace, `#14161a` on public/auth pages) with white text; blue (`#2f5bea` / `#526784`) is used sparingly for accents, links, and focus.
   - **Dark mode** (`html.dark` / `data-theme="dark"`): zero-blue pure carbon canvas (`#0a0a0a` / `#0e0e0e` sidebar / `#141414` cards), crisp white-alpha hairlines (`rgba(255, 255, 255, 0.08)`), neutral Zinc text (`#f4f4f5` / `#a1a1aa` / `#71717a`), and high-contrast inverted ink primary buttons (`#f4f4f5` with `#0a0a0a` text).
4. **Editorial Brand Mark + Crisp System Typography**
   - Brand wordmark (`.q-wordmark`) is pure selectable **italic serif** (`Georgia, 'Times New Roman', 'Noto Serif SC', serif`, `700`, `letter-spacing: -0.075em`) — *QueryOne* with a `0.58em` italic *api* suffix — no clunky icon beside it.
   - UI copy uses native Apple/CJK sans (`-apple-system, BlinkMacSystemFont, "SF Pro Display", "SF Pro Text", "PingFang SC", ...`) with tight negative heading tracking (`-0.025em` to `-0.045em`).
   - All numeric data, KPIs, prices, timestamps, and table cells use `font-variant-numeric: tabular-nums` and `'JetBrains Mono'` for code/keys.
5. **Generous Squircle Geometry**
   - Pill (`999px`) for buttons, tabs, segmented switches, filter chips, and badges.
   - `16px–20px` for cards, panels, modals, floating menus, and inputs (`26px` full-capsule inputs/buttons on Auth pages).
   - `12px` for nested menu items and dropdown options.
6. **Fluid Spring Motion & Accessibility**
   - Default easing: `cubic-bezier(0.22, 1, 0.36, 1)` (spring settle) and `cubic-bezier(0.16, 1, 0.3, 1)` (snappy out).
   - Tactile micro-feedback (`active: scale(0.97)` on buttons), sliding active indicator pills for nav/tabs, subtle `qFadeUp` (`8px`, `340ms`) entrance with `40ms` stagger, and a synchronized View Transition circular ripple for Light ↔ Dark switching.
   - Always honor `prefers-reduced-motion: reduce`, `prefers-reduced-transparency: reduce`, and `@supports not (backdrop-filter: blur(...))`.

## Quick Reference: Core Palette

| Role | Light Mode (Workspace / Public) | Dark Mode (Pure Monochrome Carbon) |
| :--- | :--- | :--- |
| App Canvas | `#f7f8fa` / `#fbfbfc` | `#0a0a0a` (zero-blue carbon) |
| Primary Surface (Card) | `#ffffff` | `#141414` |
| Subtle Surface / Input | `#f5f6f8` / `#f4f5f7` | `#18181b` / `#1b1b1b` |
| Hairline Border | `#e9ecf1` / `#e3e6eb` | `rgba(255, 255, 255, 0.08)` |
| Primary Text | `#1b2028` / `#14161a` | `#f4f4f5` |
| Secondary Text | `#525d6c` / `#5b6270` | `#a1a1aa` |
| Muted Text | `#687385` / `#8a91a0` | `#71717a` |
| Primary Button | `#252d39` (hover `#384354`) / `#14161a` | `#f4f4f5` (hover `#ffffff`) with `#0a0a0a` ink |
| Accent / Focus | `#526784` (workspace) / `#2f5bea` (public) | `#f4f4f5` / `rgba(255, 255, 255, 0.34)` |
| Floating Glass Panel | `rgba(255, 255, 255, 0.72–0.93)` + `blur(18px)` | `rgba(22, 22, 24, 0.90–0.95)` + `blur(18px)` |

For the complete CSS custom property tokens, see [references/tokens.md](./references/tokens.md).

## Context-Specific Archetypes

Choose the archetype that matches the page you are building:

- **Workspace Console (`.workspace-shell`)**: Fixed `256px` quiet sidebar (`#f7f8fa` / `#0c0f16`) with sliding active pill + collapsible edge handle, `65px` sticky frosted header, flat cards with `20px` radius, `18px` metric/insight cards with `-3px` hover lift, clean tables (`#f8f9fb` / `#171d29` header).
- **Public / Marketing Shell (`.bili-home-shell`)**: `max-width: 1180px` container, `60px` sticky frosted header with centered glass pill tab switcher (`.bili-glass-tabs`), ink-black primary CTAs, restrained `#2f5bea` royal blue accent, high-contrast `#111318` dark showcase/code blocks.
- **Split Auth Shell (`.q-auth-shell`)**: `54fr / 46fr` desktop split — sticky ambient visual with neutral fade scrim on the left, centered `384px` form on the right with `52px`-tall `26px`-radius borderless soft-filled capsule inputs that subtly scale (`1.012`) on focus.
- **Catalog / Model Plaza**: `20px` filter bar with `999px` toggle chips (`aria-pressed="true"` → `#293649`), segmented grid/list switcher, `16px` cards with 2-line clamped summaries and 2-column tabular footer metrics.

For copy-pasteable CSS and component recipes, see [references/components-and-patterns.md](./references/components-and-patterns.md).

## Workflow When Applying This Skill

1. **Identify the surface context** (Workspace, Public/Marketing, Auth, or Floating Overlay) and load the matching token set from [references/tokens.md](./references/tokens.md).
2. **In this repository**, reuse existing classes (`.workspace-shell`, `.card`, `.btn-primary`, `.btn-secondary`, `.input`, `.q-liquid-menu`, `.q-wordmark`, `.q-fade-up`, `.q-card-lift`) and CSS variables rather than duplicating hardcoded colors.
3. **In standalone apps/prototypes**, copy the `:root` and `:root.dark` token blocks from [references/tokens.md](./references/tokens.md) and apply the component patterns from [references/components-and-patterns.md](./references/components-and-patterns.md).
4. **Verify both Light and Dark modes** before finishing:
   - Check contrast of primary, secondary, and muted text on both neutral cards and frosted floating menus.
   - Confirm numeric columns and KPIs use `tabular-nums`.
   - Confirm mobile inputs use `font-size: 16px` (prevents iOS Safari auto-zoom) and touch targets meet `>= 40px` where applicable.
   - Confirm `prefers-reduced-motion` disables non-essential animations.

## Anti-Patterns (Never Do)

- **Do not** put `backdrop-filter: blur(...)` or heavy shadows on normal content cards inside the workspace — glass is for floating/sticky UI only.
- **Do not** use the legacy `#fb7299` Bilibili pink or neon rainbow gradients from `tokens.css` as default QueryOne brand colors.
- **Do not** use sharp `2px–4px` corners on cards/inputs or mix inconsistent radii across sibling controls.
- **Do not** fade dropdown/menu text opacity or blur text layers; keep glyphs at `opacity: 1` with crisp contrast.
- **Do not** use generic multi-color gradient buttons in light mode; keep primary CTAs authoritative ink-black (`#252d39` / `#14161a`).

