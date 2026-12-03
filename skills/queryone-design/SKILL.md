---
name: queryone-design
description: >-
  QueryOne design system and visual language ("Quiet Neutral Surfaces + Selective Liquid Glass").
  Use whenever designing, building, restyling, or reviewing pages, dashboards, sidebars, navbars,
  brand wordmarks/badges, modals, menus, auth flows, marketing sections, or UI components in the
  QueryOne style — both inside this repository and for standalone web apps or prototypes that
  should match QueryOne's aesthetic and interaction physics.
---

# QueryOne Design System (`queryone-design`)

QueryOne's visual language pairs **quiet, high-craft neutral surfaces** with **selective frosted liquid glass** reserved strictly for floating and overlay UI. It avoids visual noise, heavy drop shadows, and neon gradients in favor of crisp typography, generous squircle radii, hairline borders, and physics-driven spring motion.

> **Important (in this repo):** `frontend/src/tokens.css` still holds legacy Bilibili Pink (`#fb7299`) defaults that are intentionally overridden by `frontend/src/styles/workspace-theme.css` (imported after it in `style.css`). Always follow the **QueryOne Quiet Neutral / Midnight Obsidian** system below — never introduce legacy pink accents.

## Core Design Principles

1. **Quiet Neutral Surfaces First**
   - Primary layouts, sidebars, cards, and tables sit on calm, flat neutral surfaces (`#f7f8fa` / `#ffffff` in light mode; `#090b10` / `#131822` in dark mode) separated by crisp `1px` hairline borders.
   - Cards have **zero or whisper-light shadows at rest**; elevation appears subtly on hover (`translateY(-2px)` to `-3px`) or on floating layers.
2. **Selective Liquid Glass (Floating UI Only)**
   - Reserve `backdrop-filter: blur(14px–28px) saturate(125%–165%)` + specular top-edge `inset 0 1px 0` rim highlights **exclusively** for floating chrome: sticky headers, centered pill tab bars, expandable theme dock, dropdown portals, date pickers, account menus, modals, and toasts.
   - Blur belongs to the backdrop only — never apply opacity fade or filter effects to menu text.
3. **Ink-Black Light Mode · Midnight Obsidian & Luminous Sapphire Dark Mode**
   - **Light mode** (`data-theme="pink-light"`): primary actions are solid deep charcoal ink (`#252d39` in workspace, `#14161a` on public/auth pages) with white text; blue (`#2f5bea` / `#526784`) is used sparingly for accents, links, and focus.
   - **Dark mode** (`html.dark` / `data-theme="dark"`): deep obsidian canvas (`#090b10` / `#0b0e14`) with a subtle top sapphire radial glow (`rgba(79, 125, 243, 0.085)`), crisp white-alpha hairlines (`rgba(255, 255, 255, 0.075)`), and luminous sapphire (`#4f7df3` → `#3b6be8` / `#6b9bff`) for primary actions and active states.
4. **Editorial Italic Serif Wordmark + Frosted Pill Sub-Product Badge**
   - The brand logo (`.q-wordmark`) is pure selectable **Georgia Bold Italic** typography — ***QueryOne*** (`letter-spacing: -0.075em`) + smaller italic ***api*** (`0.58em`, `-0.055em`) — with **no icon box beside it**.
   - Sub-sites and portals append a **trailing frosted pill badge** (`.q-wordmark__badge`, e.g., *`docs`*, *`studio`*, *`console`*, *`beta`*): full-pill capsule (`9999px`), same Georgia Bold Italic serif in muted slate ink (`#3b4e6b` light / `#cbd5e1` dark), subtle vertical white-to-ice-gray gradient fill, hairline border (`#d6dfec`), and `1px` top inner highlight.
   - In collapsed `72px` sidebars or favicons, the wordmark condenses to a single italic Georgia **`Q`**.
5. **Generous Squircle Geometry & Tabular Precision**
   - Pill (`9999px`) for buttons, tabs, segmented switches, filter chips, theme dock, and badges.
   - `16px–22px` for cards, panels, modals, floating menus, and inputs (`26px` full-capsule inputs/buttons on Auth pages); `12px` for nested menu items.
   - UI copy uses native Apple/CJK sans with tight negative heading tracking (`-0.025em` to `-0.045em`); all numeric data, KPIs, prices, timestamps, and table cells use `font-variant-numeric: tabular-nums`.
6. **Physics-Driven Spring Motion & Accessibility**
   - Default CSS spring: `cubic-bezier(0.22, 1, 0.36, 1)`. Interactive chrome (sidebar collapse, active pill travel, edge handle bounce) uses GSAP `back.out` / `elastic.out` physics.
   - Always honor `prefers-reduced-motion: reduce`, `prefers-reduced-transparency: reduce`, `@supports not (backdrop-filter: blur(...))`, and mobile `16px` input font-size (prevents iOS Safari auto-zoom).

## Navigation & Shell Architecture Summary

For full CSS, GSAP physics parameters, and state-machine logic, read [references/navigation-and-layout.md](./references/navigation-and-layout.md).

- **Workspace Sidebar (`256px` ↔ `72px`)**:
  - Flat quiet surface (`#f7f8fa` / `#0c0f16`, no blur), hidden scrollbar with persisted scroll position, mobile slide-in drawer (`< 1024px`) that auto-closes `150ms` after navigation.
  - **Edge Collapse Handle**: `28px × 64px` vertical pill straddling the right border (`right: -14px`, vertically centered) with expanded hit area. Toggling animates sidebar `width` and main `marginLeft` together (`0.62s back.out(1.7)`) while the handle itself plays an elastic jelly bounce (`scaleX: 1.48, scaleY: 0.62 → 1`, `0.86s elastic.out(1.25, 0.42)`).
  - **Liquid Sliding Active Pill**: Single floating indicator behind nav items. Uses **optimistic `pointerdown` (`pendingPath`)** so the pill starts moving immediately on press, travels with distance-scaled duration (`0.38s–0.52s back.out(1.35)`), performs a **3-stage takeoff-stretch → landing-squash → elastic-settle** deformation when moving vertically, and subtly squashes (`scaleX: 1.02, scaleY: 0.95`) when pressing an already-active item.
  - **Collapsed State (`72px`)**: Wordmark becomes `Q`, labels hide, section headings morph into `1px` horizontal divider lines, native `title` provides tooltips, and nested accordions pause expansion.
- **Sticky Frosted Top Navbar (`65px` workspace / `60px` home)**:
  - **3-Zone Layout**: Left (mobile menu toggle + Page Title/Description in console, or Brand Wordmark on solo/full-bleed routes) · Center (absolute-centered `.bili-glass-tabs` floating glass pill bar) · Right (Docs, Bell, Locale, **Hover-Expanding 3-Mode Theme Dock**, Balance Pill, Frosted Account Menu).
  - **Glass Pill Tabs & Directional Page Motion**: Active glass thumb measures `getBoundingClientRect()` from previous tab to next tab and glides over `0.42s cubic-bezier(0.22, 1, 0.36, 1)`. Switching sections triggers directional page transitions based on tab rank: higher rank → `content-slide-forward` (`+28px → 0`), lower rank → `content-slide-back` (`-28px → 0`), unranked entry → `content-slide-settle` (`+10px Y → 0`).
  - **Expandable 3-Mode Theme Dock (`.q-theme-dock`)**: Anchored in a fixed `36px × 36px` wrapper (zero layout shift); expands leftward on hover/focus from 1 active icon to **Light / Dark / System** (`260ms` spring). Theme swaps trigger a synchronized **View Transition circular `clip-path` ripple** (`540ms`) from the clicked button while temporarily freezing element transitions (`html.theme-switching`) for zero top/bottom lag.

## Quick Reference: Core Palette

| Role | Light Mode (Workspace / Public) | Dark Mode (Obsidian & Sapphire) |
| :--- | :--- | :--- |
| App Canvas | `#f7f8fa` / `#fbfbfc` | `#090b10` / `#0b0e14` (+ top sapphire aura) |
| Primary Surface (Card) | `#ffffff` | `#11151f` / `#131822` |
| Subtle Surface / Input | `#f5f6f8` / `#f4f5f7` | `#161b28` / `#19202e` |
| Hairline Border | `#e9ecf1` / `#e3e6eb` | `rgba(255, 255, 255, 0.075)` |
| Primary Text | `#1b2028` / `#14161a` | `#f1f5f9` / `#eef2f8` |
| Secondary / Muted Text | `#525d6c` / `#687385` | `#94a3b8` / `#64748b` |
| Primary Button | `#252d39` (hover `#384354`) / `#14161a` | `linear-gradient(135deg, #4f7df3, #3b6be8)` or `#eef2f8` ink-invert |
| Accent / Focus | `#526784` (workspace) / `#2f5bea` (public) | `#5b8def` / `#6b9bff` |
| Floating Glass Panel | `rgba(255, 255, 255, 0.72–0.93)` + `blur(18px)` | `rgba(18, 23, 34, 0.84–0.95)` + `blur(18px)` |

## Reference Docs (Read On Demand)

- **Tokens & Variables**: [references/tokens.md](./references/tokens.md) — complete Light/Dark CSS custom properties for Workspace, Public/Marketing, Auth, Wordmark Badge, and Theme Dock.
- **Logo, Sidebar & Navbar Logic**: [references/navigation-and-layout.md](./references/navigation-and-layout.md) — full markup, CSS, GSAP physics, optimistic routing, directional page motion, theme dock, and account menu specs.
- **Components & Surface Patterns**: [references/components-and-patterns.md](./references/components-and-patterns.md) — buttons, inputs, quiet cards & lift, floating liquid menus, auth capsules, stagger animations, and metallic/showcase cards.

## Workflow When Applying This Skill

1. **Identify the surface context** (Workspace Console, Public/Marketing, Docs/Sub-portal, Split Auth, or Floating Overlay) and load the matching token set from [references/tokens.md](./references/tokens.md).
2. **Apply brand & navigation craft** from [references/navigation-and-layout.md](./references/navigation-and-layout.md) — use the italic serif wordmark (+ frosted pill badge for sub-portals), flat sidebar with sliding active pill, and frosted sticky navbar with centered glass tabs.
3. **In this repository**, reuse existing classes (`.workspace-shell`, `.card`, `.btn-primary`, `.btn-secondary`, `.input`, `.q-liquid-menu`, `.q-wordmark`, `.q-theme-dock`, `.q-fade-up`, `.q-card-lift`) rather than duplicating hardcoded colors.
4. **Verify both Light and Dark modes** before finishing:
   - Check contrast of primary, secondary, and muted text on both flat neutral cards and frosted floating menus.
   - Confirm numeric columns and KPIs use `tabular-nums`.
   - Confirm mobile inputs use `font-size: 16px` and `prefers-reduced-motion` disables GSAP/CSS motion.

## Anti-Patterns (Never Do)

- **Do not** put `backdrop-filter: blur(...)` or heavy shadows on normal content cards or the workspace sidebar — glass is for floating/sticky UI only.
- **Do not** put a heavy colored icon box beside the `QueryOne api` wordmark; keep the wordmark pure italic serif typography (with optional trailing frosted pill badge).
- **Do not** use the legacy `#fb7299` Bilibili pink or neon rainbow gradients from `tokens.css` as default QueryOne brand colors.
- **Do not** fade dropdown/menu text opacity or blur text layers; keep glyphs at `opacity: 1` with crisp contrast.
- **Do not** cause navbar layout shift when expanding the theme switcher; keep the dock inside a fixed `36px × 36px` anchor expanding leftward.
