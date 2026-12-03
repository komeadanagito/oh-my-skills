# QueryOne Brand Logo, Sidebar & Navbar Interaction Specification

This document captures the exact visual structure, CSS, and interaction logic for QueryOne's brand wordmark, collapsible workspace sidebar, sticky frosted navbar, glass tab transitions, expandable theme dock, and account menu.

---

## 1. Brand Wordmark & Trailing Sub-Product Badge (`QueryOne api [docs]`)

QueryOne's primary brand mark is **pure selectable italic serif typography** — never pair it with a heavy square icon in headers or sidebars. Sub-products or portals (e.g., `docs`, `studio`, `console`, `beta`, `status`) append a **trailing frosted pill badge** rendered in the same italic serif face.

### Anatomy
1. **Signature (`QueryOne`)**: Georgia Bold Italic, tight tracking (`-0.075em`), `--wordmark-size` (`29px` sidebar, `36px` auth, `48px` hero, `26px` mobile).
2. **Suffix (`api`)**: Georgia Bold Italic, `0.58 × --wordmark-size`, `margin-left: 8px`, tracking `-0.055em`.
3. **Trailing Pill Badge (e.g. `docs`)**: Full-pill capsule (`border-radius: 9999px`) immediately following `api` (`margin-left: 9px`), same Georgia Bold Italic serif in muted slate-blue ink (`#3b4e6b` light / `#cbd5e1` dark), soft vertical white-to-ice-gray surface gradient, crisp `1px` hairline border, and `1px` top inner highlight.
4. **Compact / Collapsed Mark (`Q`)**: Single italic Georgia `Q` (used in `72px` collapsed sidebar and `32×32` `rx="8"` `#141923` favicon).

### Markup & CSS
```html
<span class="q-wordmark" aria-label="QueryOne api docs">
  <span class="q-wordmark__signature">QueryOne</span>
  <span class="q-wordmark__suffix">api</span>
  <span class="q-wordmark__badge">docs</span>
</span>
```

```css
.q-wordmark {
  display: inline-flex;
  align-items: baseline;
  color: var(--text-primary, #1b2028);
  white-space: nowrap;
  line-height: 1.15;
}

.q-wordmark__signature {
  font-family: Georgia, 'Times New Roman', 'Noto Serif SC', serif;
  font-size: var(--wordmark-size, 29px);
  font-style: italic;
  font-weight: 700;
  letter-spacing: -0.075em;
}

.q-wordmark__suffix {
  margin-left: 8px;
  font-family: Georgia, 'Times New Roman', serif;
  font-size: calc(var(--wordmark-size, 29px) * 0.58);
  font-style: italic;
  font-weight: 700;
  letter-spacing: -0.055em;
}

/* Trailing sub-product pill badge (e.g. docs, studio, console, beta) */
.q-wordmark__badge {
  display: inline-flex;
  align-items: center;
  justify-content: center;
  align-self: center;
  margin-left: 9px;
  padding: 0.14em 0.68em 0.18em;
  border-radius: 9999px;
  font-family: Georgia, 'Times New Roman', serif;
  font-size: calc(var(--wordmark-size, 29px) * 0.48);
  font-style: italic;
  font-weight: 700;
  line-height: 1.2;
  letter-spacing: -0.02em;
  color: #3b4e6b;
  background: linear-gradient(180deg, #ffffff 0%, #f1f5f9 100%);
  border: 1px solid #d6dfec;
  box-shadow:
    inset 0 1px 0 rgba(255, 255, 255, 0.95),
    0 1px 2px rgba(15, 23, 42, 0.04);
  transform: translateY(1px);
}

.dark .q-wordmark__badge,
[data-theme="dark"] .q-wordmark__badge {
  color: #cbd5e1;
  background: linear-gradient(180deg, rgba(255, 255, 255, 0.09) 0%, rgba(255, 255, 255, 0.04) 100%);
  border-color: rgba(255, 255, 255, 0.15);
  box-shadow:
    inset 0 1px 0 rgba(255, 255, 255, 0.12),
    0 1px 3px rgba(0, 0, 0, 0.28);
}
```

---

## 2. Workspace Sidebar (`WorkspaceSidebar`)

### 2.1 Visual & Layout Spec
- **Surface**: Quiet flat neutral (`#f7f8fa` light / `#0c0f16` dark), `1px` right border (`#e9ecf1` / `rgba(255, 255, 255, 0.07)`), **no `backdrop-filter`** and **no box-shadow**.
- **Dimensions**: Fixed left (`position: fixed; inset-y: 0; left: 0; z-index: 40; overflow: visible`).
  - Desktop (`>= 1024px`): **`256px` expanded** ↔ **`72px` collapsed**. `.workspace-main` mirrors `margin-left` (`256px` ↔ `72px`).
  - Mobile (`< 1024px`): Off-canvas drawer (`-translate-x-full` ↔ `translate-x-0`), edge handle hidden, auto-closes `150ms` after clicking any nav item.
  - Solo / full-bleed routes (e.g., Model Plaza, Top-Up, Infinite Canvas): Sidebar unmounts; `.workspace-main--solo` resets `margin-left: 0`.
- **Header (`64px` height)**: No bottom border inside `.workspace-shell`; horizontal padding `24px` (`22px` collapsed). Shows full `.q-wordmark` when expanded and single italic `Q` when collapsed.
- **Scroll Behavior**: `overflow-y: auto` with hidden scrollbar (`scrollbar-hide`); `nav.scrollTop` is persisted in app state on unmount and restored on mount.

### 2.2 Collapsible Edge Handle (`.sidebar-edge`) & Elastic Collapse Physics
A vertical pill handle straddles the right border of the sidebar on desktop:
- Size: `28px × 64px`, `border-radius: 999px`, `position: absolute; top: 50%; right: -14px; margin-top: -32px; z-index: 45`.
- Expanded invisible hit area: `::before { content: ''; position: absolute; inset: -8px -12px; }`.
- Colors: Light `#ffffff` with `1px solid #e6e8ee`, `#b0b7c3` chevron, `0 6px 16px rgba(32, 39, 53, 0.1)`; Dark `#171d2a` with `rgba(255, 255, 255, 0.1)` border, hover `#6b9bff` border.
- **GSAP Collapse/Expand Animation** (skipped on first paint or `prefers-reduced-motion`):
  ```ts
  const width = collapsed ? 72 : 256
  gsap.to(sidebar, { width, duration: 0.62, ease: 'back.out(1.7)', overwrite: 'auto' })
  gsap.to(main,    { marginLeft: width, duration: 0.62, ease: 'back.out(1.7)', overwrite: 'auto' })
  gsap.fromTo(
    edgePill,
    { scaleX: 1.48, scaleY: 0.62 },
    { scaleX: 1, scaleY: 1, duration: 0.86, ease: 'elastic.out(1.25, 0.42)', transformOrigin: 'center center', overwrite: 'auto' }
  )
  ```
- **Collapsed State Adaptations**:
  - Nav labels collapse (`max-width: 0; opacity: 0; pointer-events: none`), links center icons (`padding-inline: 0.875rem; gap: 0`), native `title` provides accessible hover tooltips.
  - Section headers (`.sidebar-section-title-collapsed`) fade out text and render a `1px` horizontal divider rule (`::after`, `#e5e7eb` light / `rgba(255,255,255,0.1)` dark).
  - Expandable parent groups do not toggle open while collapsed.

### 2.3 Liquid Sliding Active Pill (`.sidebar-active-pill`) & Physics
A single `position: absolute` indicator (`z-index: 0`) sits inside `.sidebar-nav` (`position: relative; isolation: isolate`) behind `.sidebar-link` (`z-index: 1`). Once positioned (`.sidebar-nav--pill-ready`), `.sidebar-link-active` clears its own background/border so only the floating pill renders.

- **Pill Surface**:
  - Light: `#e5eaf1`, `1px solid rgba(196, 206, 220, 0.55)`, `0 2px 10px rgba(24, 34, 52, 0.06), inset 0 1px 0 rgba(255, 255, 255, 0.78)`.
  - Dark: `rgba(91, 141, 239, 0.14)`, `1px solid rgba(107, 155, 255, 0.26)`, `0 4px 16px rgba(0, 0, 0, 0.28), inset 0 1px 0 rgba(255, 255, 255, 0.08)`.
- **Optimistic `pointerdown` (`pendingPath`)**:
  - On primary `pointerdown` (ignoring modifier keys / middle-click) of an inactive link, set `pendingPath = item.path` immediately so the pill launches toward the clicked item on press rather than waiting for router resolution. Clear `pendingPath` when `route.path` updates (or after a `650ms` safety timeout).
- **3-Stage Squash-and-Stretch Travel**:
  - Compute target rect relative to `nav` (`x = linkRect.left - navRect.left + nav.scrollLeft`, `y = linkRect.top - navRect.top + nav.scrollTop`).
  - Travel duration scales with vertical distance: `travelDuration = Math.min(0.52, 0.38 + dist * 0.00022)`.
  - Position tween: `y` uses `back.out(1.35)` (`travelDuration`); `x / width / height` use `0.36s back.out(1.15)`.
  - When `dist > 2px`, run a 3-stage deformation timeline:
    1. **Takeoff stretch** (`0.08s`, `power2.out`, `transformOrigin: dy >= 0 ? 'top center' : 'bottom center'`): `scaleY = min(1.14, 1.05 + dist * 0.00025)`, `scaleX = max(0.95, 1 / sqrt(stretchY))`.
    2. **Landing squash** (`0.10s`, `power2.inOut`, `center center`): `scaleY = max(0.93, 0.96 - dist * 0.00008)`, `scaleX = min(1.03, 1.015 + dist * 0.00004)`.
    3. **Elastic settle** (`0.34s`, `elastic.out(0.9, 0.65)`): `scaleX: 1, scaleY: 1`.
- **Active Item Press Feedback**:
  - Pressing an *already active* item squashes the pill (`scaleX: 1.02, scaleY: 0.95`, `0.10s power2.out`), releasing springs back (`0.32s back.out(1.6)`).
- **Resize & Accordion Sync**:
  - `ResizeObserver` on `nav` snaps the pill (`instant`) when `clientWidth` changes by `> 1px`.
  - Expanding/collapsing nested groups shifts the pill smoothly (`0.28s power3.out`).
- **Route Matching & Accordions**:
  - `resolveActivePath`: exact match first, otherwise longest prefix match (`currentPath.startsWith(candidate + '/')`).
  - Parent groups auto-open if any child is active; `expandOnly` groups toggle without navigating; Chevron rotates `180deg` (`200ms`); children render indented with `ml-4 border-l pl-2`.

---

## 3. Top Navbar (`AppHeader`) & Global Navigation Interactions

### 3.1 Sticky Frosted 3-Zone Header
- **Surface**: `position: sticky; top: 0; z-index: 30`; height `65px` (workspace) / `60px` (marketing home).
  - Light: `rgba(255, 255, 255, 0.84)`, `backdrop-filter: blur(16px) saturate(125%)`, `1px` bottom border `rgba(224, 228, 235, 0.6)`.
  - Dark: `rgba(14, 18, 26, 0.78)`, `backdrop-filter: blur(18px) saturate(140%)`, `1px` bottom border `rgba(255, 255, 255, 0.075)`.
  - `@media (prefers-reduced-transparency: reduce)`: solid `#ffffff` / `#0e121a`, `backdrop-filter: none`.
- **3 Zones**:
  1. **Left**: Mobile hamburger (`lg:hidden`) + either **Page Title (`17px`, `600`, `-0.025em`) & Description** (console routes) OR **Brand Wordmark** (solo/public routes).
  2. **Center**: Absolute-centered floating glass pill tab bar (`.bili-glass-tabs`, `left: 50%; top: 50%; transform: translate(-50%, -50%)`).
  3. **Right**: Utility cluster — Docs link, Announcement Bell, Locale Switcher, **Expandable 3-Mode Theme Dock**, Balance Pill, and Avatar Dropdown.

### 3.2 Centered Glass Pill Tabs (`.bili-glass-tabs`) & Directional Page Transitions
- **Outer Capsule**: `padding: 3px`, `border-radius: 999px`, `backdrop-filter: blur(18px) saturate(165%)`, light `rgba(255, 255, 255, 0.46)` + `1px solid rgba(255, 255, 255, 0.72)` + `inset 0 1px 0 rgba(255, 255, 255, 0.85)`; dark `rgba(24, 24, 27, 0.68)` + `rgba(255, 255, 255, 0.12)`.
- **Sliding Glass Thumb (`.bili-glass-tabs__thumb`)**:
  - `height: calc(100% - 6px)`, `border-radius: 999px`, light `rgba(255, 255, 255, 0.78)` with specular top highlight; dark `rgba(255, 255, 255, 0.14)`.
  - Transition: `transform 0.42s cubic-bezier(0.22, 1, 0.36, 1), width 0.42s cubic-bezier(0.22, 1, 0.36, 1)`.
  - **Slide Logic (`moveGlassThumb`)**:
    1. Keep module-level `previousTab` so transitions work even when header components remount across routes.
    2. Add `.is-instant` (`transition: none`), position thumb to `previousTab`'s `getBoundingClientRect()` (`width` and `translateX(box.left - navBox.left)`).
    3. On `requestAnimationFrame`, remove `.is-instant` and apply target tab's `width` and `translateX`.
    4. Re-measure on `window.resize`, `section` change, and `locale` change.
- **Directional Page Content Transitions**:
  - Assign an ordered integer rank to each top-level tab (`0..N`).
  - Navigating to a higher rank plays `.content-slide-forward` (`opacity: 0; translateX(28px) → none`, `420ms cubic-bezier(0.22, 1, 0.36, 1)`).
  - Navigating to a lower rank plays `.content-slide-back` (`opacity: 0; translateX(-28px) → none`, `420ms cubic-bezier(0.22, 1, 0.36, 1)`).
  - Entering from an unranked route plays `.content-slide-settle` (`opacity: 0; translateY(10px) → none`, `320ms ease`).

### 3.3 Hover-Expanding 3-Mode Theme Dock (`.q-theme-dock`) + View Transition Ripple
- **Zero Layout Shift Anchor**: `.q-theme-dock-wrap` is fixed at `36px × 36px`. Inside it, `.q-theme-dock` is `position: absolute; right: 0; top: 50%; transform: translateY(-50%)` so hovering or keyboard-focusing (`:has(:focus-visible)`) expands the glass capsule **leftward** without shifting neighboring navbar items.
- **3 Modes (`Light` · `Dark` · `System`)**:
  - Collapsed: only `.is-active` button has `width: 28px; opacity: 1; scale(1)`; inactive buttons collapse to `width: 0; opacity: 0; scale(0.75); pointer-events: none`.
  - Expanded (`.is-open` or `:has(:focus-visible)`): all 3 buttons animate to `width: 28px; margin: 0 1px; opacity: 1; scale(1)` over `260ms cubic-bezier(0.22, 1, 0.36, 1)`.
  - Selecting `System` clears `localStorage.theme` and listens to `matchMedia('(prefers-color-scheme: dark)')`.
- **Synchronized Circular Ripple (`toggleLiquidThemeWithTransition`)**:
  - Measures click/button center `(x, y)` and corner radius `Math.hypot(max(x, W - x), max(y, H - y))`, writes `--theme-x`, `--theme-y`, `--theme-r` on `<html>`.
  - Adds `html.theme-switching` (`transition: none !important` on all descendants) so header, sidebar, and body swap in the exact same frame with zero lag.
  - Runs `document.startViewTransition` with `@keyframes q-theme-ripple` (`clip-path: circle(0px ...) → circle(var(--theme-r) ...)`, `540ms cubic-bezier(0.22, 1, 0.36, 1)`). Falls back to instant double-rAF swap when unsupported or `prefers-reduced-motion: reduce`.

### 3.4 Balance Pill & Frosted Account Menu (`.account-menu`)
- **Balance Pill (`.account-balance-pill`)**:
  - `height: 36px`, `padding: 0 12px`, `border-radius: 14px`, dual-layer gradient border (`padding-box` solid fill + `border-box` `#7eb6ff → #ff8fa3` light / `#5b8def → #818cf8` dark).
  - **Interactions**: Click toggles display currency (`CNY ¥ ↔ USD $`); hover/focus reveals a frosted `w-72` breakdown card (currency segmented toggle, available balance, temporary balance + live countdown, frozen balance, total).
- **User Avatar Dropdown (`.account-menu`)**:
  - Trigger: `40px × 40px` circular avatar button (`.bili-account--avatar`) with automatic fallback chain (custom avatar → mailbox avatar → uppercase initial on `#293444` / `#222b3e`).
  - Panel: `width: 320px`, `border-radius: 22px`, heavy frosted glass (`rgba(255,255,255,0.62)` + `blur(28px) saturate(160%)` light; `rgba(16,20,30,0.94)` dark), `inset 0 1px 0` top rim highlight.
  - Structure: Identity header (48px avatar + name + pill role badge + email) → embedded frosted balance card (`16px` radius, `28px` `-0.04em` tabular amount, 2-col primary/secondary CTAs) → quick-nav links (`40px` min-height, `10px` radius) → separated danger logout footer (`#e11d48` / `#fb7185`).
  - Motion: `opacity: 0; scale(0.95) translateY(-4px) → 1` (`200ms ease`); closes on outside click or route navigation.
