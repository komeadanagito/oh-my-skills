# QueryOne Design Tokens Reference

## 1. Workspace & Global Tokens (Light + Dark)

These tokens match `frontend/src/styles/workspace-theme.css` (the authoritative override layer in QueryOne).

```css
/* ==========================================================================
   QUERYONE LIGHT MODE — Quiet Neutral Paper & Charcoal Ink
   ========================================================================== */
:root,
:root[data-theme="pink-light"] {
  color-scheme: light;

  /* Typography */
  --font-sans: -apple-system, BlinkMacSystemFont, "SF Pro Display", "SF Pro Text",
    "PingFang SC", "Hiragino Sans GB", "Noto Sans SC", "Microsoft YaHei", sans-serif;
  --font-mono: 'JetBrains Mono', ui-monospace, SFMono-Regular, Menlo, Monaco, Consolas, monospace;
  --font-serif-brand: Georgia, 'Times New Roman', 'Noto Serif SC', serif;

  /* Surfaces (Quiet Neutral) */
  --bg-app-ambient: #f7f8fa;
  --bg-app: #f7f8fa;
  --liquid-card-bg: #ffffff;
  --liquid-nav-bg: #f7f8fa;
  --liquid-header-bg: rgba(255, 255, 255, 0.88);

  --glass-sidebar: #f7f8fa;
  --glass-header: rgba(255, 255, 255, 0.88);
  --glass-card: #ffffff;
  --glass-card-subtle: #f5f6f8;
  --glass-bg: rgba(255, 255, 255, 0.86);
  --glass-bg-strong: rgba(255, 255, 255, 0.93);
  --glass-hover: #eef0f3;
  --glass-active: #e9ecf1;
  --glass-input: #f5f6f8;

  /* Hairline Borders */
  --glass-border: rgba(216, 221, 229, 0.65);
  --glass-border-subtle: #edf0f3;
  --border-default: #e3e6eb;
  --border-focus: #75849b;

  /* Text Hierarchy */
  --text-primary: #1b2028;
  --text-secondary: #525d6c;
  --text-muted: #687385;
  --text-inverse: #ffffff;

  /* Brand & Semantic Accents */
  --accent-primary: #252d39;
  --accent-soft: #edf0f4;
  --live-color: #526d91;
  --success-color: #10b981;
  --warning-color: #f59e0b;
  --danger-color: #ef4444;

  /* Slate Primary Scale (Tailwind rgb(var(...) / <alpha-value>)) */
  --color-primary-50: 246 247 249;
  --color-primary-100: 235 238 242;
  --color-primary-200: 216 222 231;
  --color-primary-300: 174 185 201;
  --color-primary-400: 120 137 160;
  --color-primary-500: 82 103 132;
  --color-primary-600: 53 73 101;
  --color-primary-700: 37 48 65;
  --color-primary-800: 29 38 51;
  --color-primary-900: 22 29 40;
  --color-primary-950: 16 22 31;

  /* Elevation & Blur (Glass Reserved for Floating UI) */
  --shadow-glass: none;
  --shadow-sticky: 0 2px 8px rgba(25, 35, 52, 0.025);
  --shadow-float: 0 14px 40px rgba(25, 35, 52, 0.1);
  --shadow-modal: 0 24px 64px rgba(25, 35, 52, 0.14);
  --glass-blur: blur(18px) saturate(130%);
  --glass-blur-subtle: blur(12px) saturate(120%);

  /* Squircle Radii */
  --radius-xs: 8px;
  --radius-sm: 12px;
  --radius-md: 16px;
  --radius-lg: 20px;
  --radius-card: 20px;
  --radius-pill: 9999px;

  /* Motion */
  --ease-spring: cubic-bezier(0.22, 1, 0.36, 1);
  --ease-out: cubic-bezier(0.16, 1, 0.3, 1);
  --dur-micro: 120ms;
  --dur-short: 200ms;
  --dur-long: 340ms;

  /* Layout & Spacing */
  --space-3xs: 2px;
  --space-2xs: 4px;
  --space-xs: 8px;
  --space-sm: 12px;
  --space-md: 16px;
  --space-lg: 24px;
  --space-xl: 40px;
  --space-2xl: 64px;
  --container: 1200px;
  --color-scrollbar: rgba(89, 104, 128, 0.3);
}

/* ==========================================================================
   QUERYONE DARK MODE — Midnight Obsidian & Luminous Sapphire
   ========================================================================== */
:root.dark,
:root[data-theme="dark"] {
  color-scheme: dark;

  --bg-app-ambient:
    radial-gradient(ellipse 70% 42% at 50% -12%, rgba(79, 125, 243, 0.085) 0%, transparent 65%),
    #090b10;
  --bg-app: #090b10;
  --liquid-card-bg: #11151f;
  --liquid-nav-bg: #0c0f16;
  --liquid-header-bg: rgba(12, 15, 22, 0.84);

  --glass-sidebar: #0c0f16;
  --glass-header: rgba(12, 15, 22, 0.84);
  --glass-card: #11151f;
  --glass-card-subtle: #161b28;
  --glass-bg: rgba(17, 21, 31, 0.88);
  --glass-bg-strong: rgba(18, 23, 34, 0.95);
  --glass-hover: #1b2232;
  --glass-active: rgba(91, 141, 239, 0.15);
  --glass-input: #151a26;

  --glass-border: rgba(255, 255, 255, 0.075);
  --glass-border-subtle: rgba(255, 255, 255, 0.05);
  --border-default: rgba(148, 163, 184, 0.14);
  --border-focus: #6b9bff;

  --text-primary: #f1f5f9;
  --text-secondary: #94a3b8;
  --text-muted: #64748b;
  --text-inverse: #090b10;

  --accent-primary: #5b8def;
  --accent-soft: rgba(91, 141, 239, 0.14);
  --accent-gradient: linear-gradient(135deg, #5b8def 0%, #3b6be8 100%);
  --live-color: #6b9bff;
  --success-color: #34d399;
  --warning-color: #fbbf24;
  --danger-color: #f87171;

  /* Luminous Sapphire Primary Scale */
  --color-primary-50: 239 245 255;
  --color-primary-100: 219 234 254;
  --color-primary-200: 191 219 254;
  --color-primary-300: 147 197 253;
  --color-primary-400: 112 162 255;
  --color-primary-500: 79 125 243;
  --color-primary-600: 59 107 232;
  --color-primary-700: 45 86 204;
  --color-primary-800: 37 68 164;
  --color-primary-900: 30 56 132;
  --color-primary-950: 19 35 84;

  --shadow-glass: 0 1px 2px rgba(0, 0, 0, 0.36), inset 0 1px 0 rgba(255, 255, 255, 0.04);
  --shadow-sticky: 0 4px 16px rgba(0, 0, 0, 0.3);
  --shadow-float: 0 18px 44px rgba(0, 0, 0, 0.52), 0 0 0 1px rgba(255, 255, 255, 0.07);
  --shadow-modal: 0 28px 72px rgba(0, 0, 0, 0.68), 0 0 0 1px rgba(255, 255, 255, 0.09);
  --color-scrollbar: rgba(148, 163, 184, 0.24);
}
```

## 2. Public / Marketing Shell Tokens (`.bili-home-shell`)

```css
.q-home-shell {
  --h-bg: #fbfbfc;
  --h-surface: #ffffff;
  --h-surface-2: #f4f5f7;
  --h-ink-card: #111318;
  --h-ink-card-text: #f5f6f8;
  --h-line: rgba(17, 19, 24, 0.08);
  --h-line-strong: rgba(17, 19, 24, 0.16);
  --h-text: #14161a;
  --h-text-2: #5b6270;
  --h-text-3: #8a91a0;
  --h-accent: #2f5bea;
  --h-accent-soft: rgba(47, 91, 234, 0.1);
  --h-btn-bg: #14161a;
  --h-btn-text: #ffffff;
  --h-shadow-card: 0 1px 2px rgba(17, 19, 24, 0.04), 0 8px 24px rgba(17, 19, 24, 0.05);
  --h-shadow-pop: 0 2px 4px rgba(17, 19, 24, 0.05), 0 18px 40px rgba(17, 19, 24, 0.1);
  --h-header-bg: rgba(251, 251, 252, 0.82);
  --h-code-bg: #111318;
  --h-code-text: #e8eaef;
  --h-ease: cubic-bezier(0.22, 1, 0.36, 1);
  --h-radius: 16px;
}

.dark .q-home-shell {
  --h-bg: #0b0e14;
  --h-surface: #131822;
  --h-surface-2: #19202e;
  --h-ink-card: #161c28;
  --h-ink-card-text: #eef2f8;
  --h-line: rgba(255, 255, 255, 0.085);
  --h-line-strong: rgba(255, 255, 255, 0.16);
  --h-text: #eef2f8;
  --h-text-2: #a4b1c6;
  --h-text-3: #74839c;
  --h-accent: #6b9bff;
  --h-accent-soft: rgba(107, 155, 255, 0.15);
  --h-btn-bg: #eef2f8;
  --h-btn-text: #0b0e14;
  --h-shadow-card: 0 2px 6px rgba(0, 0, 0, 0.34), 0 12px 30px rgba(0, 0, 0, 0.28);
  --h-shadow-pop: 0 4px 10px rgba(0, 0, 0, 0.4), 0 20px 46px rgba(0, 0, 0, 0.52);
  --h-header-bg: rgba(11, 14, 20, 0.78);
  --h-code-bg: #090c11;
}
```

## 3. Auth Shell Tokens (`.q-auth-shell`)

```css
.q-auth-shell {
  --auth-ground: #ffffff;
  --auth-ink: #14161a;
  --auth-muted: #60646c;
  --auth-line: #e6e8ec;
  --auth-soft: #f5f6f8;
  --auth-control-radius: 26px;
}

.dark .q-auth-shell {
  --auth-ground: #0b0e14;
  --auth-ink: #eef2f8;
  --auth-muted: #94a3b8;
  --auth-line: rgba(255, 255, 255, 0.1);
  --auth-soft: #151b27;
}
```

## 4. Theme Initialization & Persistence

QueryOne prevents FOUC by setting both `data-theme` (`"pink-light"` or `"dark"`) and `.dark` on `<html>` in an inline `<head>` script before app mount, synced with `localStorage.getItem('theme')` and `prefers-color-scheme: dark`.

