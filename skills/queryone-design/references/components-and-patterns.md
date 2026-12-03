# QueryOne Component & Interaction Patterns

## 1. Editorial Brand Wordmark (`.q-wordmark`)

Text stays selectable; no decorative icon next to the wordmark.

```html
<span class="q-wordmark" aria-label="QueryOne api">
  <span class="q-wordmark__signature">QueryOne</span>
  <span class="q-wordmark__suffix">api</span>
</span>
```

```css
.q-wordmark {
  display: inline-flex;
  align-items: baseline;
  color: inherit;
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
```

Favicon mark: `32x32` rounded square (`rx="8"`, fill `#141923`) with centered white italic Georgia `Q`.

## 2. Buttons & Inputs

- **Primary Button**: Pill (`border-radius: 9999px`), `padding: 10px 16px`, `font-size: 14px`, `font-weight: 600`, `active:scale(0.97)`.
  - Light: `#252d39` (hover `#384354`), `#fff` text, no shadow.
  - Dark: `linear-gradient(135deg, #4f7df3 0%, #3b6be8 100%)`, border `1px solid rgba(147, 185, 255, 0.26)`, shadow `0 4px 16px rgba(59, 107, 232, 0.3), inset 0 1px 0 rgba(255, 255, 255, 0.2)`.
- **Secondary Button**:
  - Light: `#ffffff`, `1px solid #e0e5ec`, hover `#f4f6f9`.
  - Dark: `#19202e`, `1px solid rgba(255, 255, 255, 0.1)`, hover `#212b3d`.
- **Workspace Input**: `border-radius: 16px`, quiet fill `#f5f6f8` (light) / `#161c28` (dark), transitions to `#ffffff` / `#1b2333` on `:focus` with `#97a5b9` / `#6b9bff` focus border.
- **Auth Capsule Input**: `min-height: 52px`, `border-radius: 26px`, borderless soft fill `#f5f6f8` / `#151b27`, parent capsule scales smoothly to `scale(1.012)` on focus (`380ms cubic-bezier(0.22, 1, 0.36, 1)`).

## 3. Quiet Workspace Cards & Metric Lift

Cards inside `.workspace-shell` are flat at rest and lift gently only when interactive.

```css
.card {
  background: #ffffff;
  border: 1px solid #e9ecf1;
  border-radius: 20px;
  box-shadow: none;
}
.dark .card {
  background: #131822;
  border-color: rgba(255, 255, 255, 0.075);
  box-shadow: 0 1px 2px rgba(0, 0, 0, 0.28), inset 0 1px 0 rgba(255, 255, 255, 0.035);
}

.q-card-lift {
  transition: transform 0.2s cubic-bezier(0.22, 1, 0.36, 1), border-color 0.2s ease, box-shadow 0.2s ease;
}
.q-card-lift:hover {
  transform: translateY(-2px);
  border-color: #d5dce6;
  box-shadow: 0 12px 28px -14px rgba(20, 30, 48, 0.14);
}
.dark .q-card-lift:hover {
  border-color: rgba(107, 155, 255, 0.28);
  box-shadow: 0 14px 32px -12px rgba(0, 0, 0, 0.52);
}
```

## 4. Floating Liquid Glass Chrome

Apply **only** to sticky headers, glass tab pills, dropdown menus, date pickers, modals, and toasts.

### Floating Dropdown / Menu (`.q-liquid-menu`)
```css
.q-liquid-menu {
  color: #172033;
  background: rgb(255 255 255 / 72%);
  border: 1px solid rgb(255 255 255 / 82%);
  border-radius: 20px;
  box-shadow:
    0 12px 32px rgb(30 41 59 / 12%),
    0 0 0 1px rgb(148 163 184 / 18%),
    inset 0 1px 0 #ffffff;
  backdrop-filter: blur(18px) saturate(1.3);
  -webkit-backdrop-filter: blur(18px) saturate(1.3);
}
.dark .q-liquid-menu {
  color: #e6ecf6;
  background: rgb(20 26 38 / 90%);
  border-color: rgb(255 255 255 / 11%);
  box-shadow:
    0 18px 44px rgb(0 0 0 / 56%),
    0 0 0 1px rgb(107 155 255 / 12%),
    inset 0 1px 0 rgb(255 255 255 / 8%);
}
```

### Centered Glass Pill Tab Switcher (`.bili-glass-tabs`)
- Outer track: `padding: 3px`, `border-radius: 999px`, `background: rgba(255, 255, 255, 0.46)`, `backdrop-filter: blur(18px) saturate(165%)`, `inset 0 1px 0 rgba(255, 255, 255, 0.85)`.
- Sliding thumb (`.bili-glass-tabs__thumb`): `border-radius: 999px`, `background: rgba(255, 255, 255, 0.78)`, `transition: transform 0.42s cubic-bezier(0.22, 1, 0.36, 1), width 0.42s cubic-bezier(0.22, 1, 0.36, 1)`.

## 5. Synchronized View Transition Theme Ripple

When toggling Light ↔ Dark, freeze per-element CSS transitions (`html.theme-switching`) and expand a circular `clip-path` ripple from the clicked button coordinates (`--theme-x`, `--theme-y`, `--theme-r`) using `document.startViewTransition`.

```css
html.theme-switching *,
html.theme-switching *::before,
html.theme-switching *::after {
  transition: none !important;
}
::view-transition-old(root),
::view-transition-new(root) {
  animation: none;
  mix-blend-mode: normal;
}
::view-transition-old(root) { z-index: 1; }
::view-transition-new(root) {
  z-index: 9999;
  animation: q-theme-ripple 0.54s cubic-bezier(0.22, 1, 0.36, 1) forwards;
}
@keyframes q-theme-ripple {
  from { clip-path: circle(0px at var(--theme-x, 95%) var(--theme-y, 32px)); }
  to   { clip-path: circle(var(--theme-r, 150vmax) at var(--theme-x, 95%) var(--theme-y, 32px)); }
}
```

## 6. Entrance & Stagger Motion

```css
@keyframes qFadeUp {
  from { opacity: 0; transform: translateY(8px); }
  to   { opacity: 1; transform: translateY(0); }
}
.q-fade-up { animation: qFadeUp 0.34s cubic-bezier(0.22, 1, 0.36, 1) both; }
.q-stagger-1 { animation-delay: 40ms; }
.q-stagger-2 { animation-delay: 80ms; }
.q-stagger-3 { animation-delay: 120ms; }
.q-stagger-4 { animation-delay: 160ms; }
```

## 7. Special Showcase Accent Patterns (Optional)

- **Brushed-Metal Tier Cards** (`.aff-bank-card` — Apple Card inspired): `24px` radius, `140deg` subtle metallic gradient (Silver `#fafbfc → #e6e9f0`, Sapphire `#f5f9ff → #dbe9fc`, Gold `#fdfbf6 → #efe3ca`) with diagonal `.aff-bank-sheen` overlay and EMV chip motif.
- **Dark Interactive Showcase Card** (`.topup-card`): `22px` radius, subtle 3D perspective tilt, translucent dark frosted info panel (`rgba(10, 14, 26, 0.5)` + `blur(18px)`), tabular pricing, and pill actions.

