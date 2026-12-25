# Implementation Patterns

Use this reference when building client-facing SaaS apps, landing pages, onboarding flows, pricing pages, auth surfaces, settings screens, or dashboards for non-technical users. Patterns target **Next.js App Router, Tailwind CSS, shadcn/ui, Radix UI, `lucide-react`, `react-hook-form`, `zod`, and `sonner`**.

Adapt every pattern to the current repo. Keep tokens, copy, and component APIs that already work.

Every `{placeholder}` is a slot. Replace it with a fact from this product. If you cannot fill a testimonial, a logo row, a metric, or a compliance line with something real, delete that block. Do not invent a customer, a rating, or a certification.

Dials live in `SKILL.md`. Color, type, and radius rules live in `design-language.md`. Behavior lives in `interaction-language.md`. Motion durations live in `motion-and-icons.md`.

---

## Package Stack Patterns

- **App framework:** Next.js App Router. Keep a `(marketing)` layout (header + footer) separate from an `(app)` layout (sidebar + mobile bottom bar).
- **Styling:** Tailwind CSS with `clsx`, `tailwind-merge`, and `cn(...)`. Route color through the semantic variables below.
- **Tailwind version:** The sheet below is Tailwind v4 (`@import "tailwindcss"`, `@theme inline`). On v3, keep the same `:root` and `.dark` variables and map them in `tailwind.config.js`. Do not paste `bg-linear-to-*` into a v3 project. The samples use arbitrary gradients and `origin-[var(...)]`, which work in both.
- **Component base:** shadcn/ui + Radix. Extend `components/ui/*` before adding a second button or input.
- **Radius, once:** Set `--radius: 0.5rem` in the sheet. In `components/ui/button.tsx` and `input.tsx`, use `rounded-lg` (8px). shadcn's default `rounded-md` resolves to 6px with this radius. Do not re-specify a new radius on every screen.
- **Icons:** `lucide-react`, or `@phosphor-icons/react` when the product wants a warmer set. One family per screen. Brand marks come from `simple-icons` or the official SVG.
- **Images:** Next.js `<Image />` for content photos and screenshots (`fill` + `sizes`, or explicit width and height). A raw `<img>` is fine for a remote widget or a blob preview the optimizer cannot handle.
- **Forms:** `react-hook-form` + `zod` with shadcn `<FormLabel>` visible above every field.
- **Motion:** `transition-[color,background-color,box-shadow,transform]`. Durations come from `motion-and-icons.md`. Do not add `transition-all`.
- **Toasts:** `sonner` for nonblocking notes. Validation and payment failures stay inline next to the action.
- **Fonts:** `next/font/google` or `next/font/local`, `display: "swap"`, subset `["latin"]`. The pair comes from `design-language.md`. Google faces used there: Fraunces, Newsreader, Figtree, Source Sans 3, Instrument Serif, Source Serif 4, Manrope, Outfit, Literata, Geist. Load a licensed local file with `next/font/local` only when the license is in the repo.
- **Animation plugins:** `animate-in` needs `tailwindcss-animate` (v3) or `tw-animate-css` (v4). If neither is installed, use a CSS transition.

---

## Semantic Token Setup (Light + Dark)

This is the only OKLCH sheet in the skill. `--input` clears 3:1 against the canvas and against white. `--muted-foreground` and `--primary-foreground` clear 4.5:1 as text. `--border` is a quieter card edge. `--success` is dark enough to use as small text on white, and light enough in `.dark` to read on a card.

```css
/* app/globals.css — Tailwind v4. On v3, keep :root and .dark and map colors in the config.
   162 and 75 are the worked example for a calm green operations product.
   Replace both hues from the art direction in design-language.md before shipping.
   At saturated green and blue hues some L/C values sit slightly outside sRGB and are
   gamut-mapped by the browser; contrast still clears AA after mapping. */
@import "tailwindcss";

:root {
  color-scheme: light;
  --brand-hue: 162; /* example only — replace */
  --neutral-hue: 75; /* example only — replace */

  --background: oklch(0.99 0.004 var(--neutral-hue));
  --foreground: oklch(0.19 0.015 var(--neutral-hue));
  --card: oklch(1 0 0);
  --card-foreground: oklch(0.19 0.015 var(--neutral-hue));
  --popover: oklch(1 0 0);
  --popover-foreground: oklch(0.19 0.015 var(--neutral-hue));
  --muted: oklch(0.955 0.007 var(--neutral-hue));
  --muted-foreground: oklch(0.47 0.012 var(--neutral-hue));
  --border: oklch(0.78 0.012 var(--neutral-hue));
  --input: oklch(0.64 0.014 var(--neutral-hue));
  --ring: oklch(0.5 0.13 var(--brand-hue));
  --primary: oklch(0.49 0.13 var(--brand-hue));
  --primary-foreground: oklch(0.99 0.003 var(--brand-hue));
  --secondary: oklch(0.94 0.015 var(--brand-hue));
  --secondary-foreground: oklch(0.26 0.04 var(--brand-hue));
  --accent: oklch(0.95 0.012 var(--brand-hue));
  --accent-foreground: oklch(0.24 0.03 var(--brand-hue));
  --destructive: oklch(0.55 0.2 25);
  --destructive-foreground: oklch(0.99 0 0);
  --success: oklch(0.49 0.12 150);
  --success-foreground: oklch(0.99 0 0);
  --warning: oklch(0.72 0.15 75);
  --warning-foreground: oklch(0.32 0.06 75);
  --radius: 0.5rem;
}

.dark,
[data-theme="dark"] {
  color-scheme: dark;
  --background: oklch(0.145 0.01 var(--neutral-hue));
  --foreground: oklch(0.95 0.006 var(--neutral-hue));
  --card: oklch(0.185 0.011 var(--neutral-hue));
  --card-foreground: oklch(0.95 0.006 var(--neutral-hue));
  --popover: oklch(0.22 0.012 var(--neutral-hue));
  --popover-foreground: oklch(0.95 0.006 var(--neutral-hue));
  --muted: oklch(0.23 0.01 var(--neutral-hue));
  --muted-foreground: oklch(0.71 0.01 var(--neutral-hue));
  --border: oklch(1 0 0 / 0.18);
  --input: oklch(1 0 0 / 0.42);
  --ring: oklch(0.66 0.13 var(--brand-hue));
  --primary: oklch(0.64 0.12 var(--brand-hue));
  --primary-foreground: oklch(0.14 0.02 var(--brand-hue));
  --secondary: oklch(0.25 0.02 var(--brand-hue));
  --secondary-foreground: oklch(0.92 0.02 var(--brand-hue));
  --accent: oklch(0.27 0.02 var(--brand-hue));
  --accent-foreground: oklch(0.95 0.01 var(--brand-hue));
  --destructive: oklch(0.70 0.16 25);
  --destructive-foreground: oklch(0.14 0.02 25);
  --success: oklch(0.74 0.13 150);
  --success-foreground: oklch(0.16 0.03 150);
  --warning: oklch(0.78 0.14 80);
  --warning-foreground: oklch(0.22 0.04 75);
}

@theme inline {
  --color-background: var(--background);
  --color-foreground: var(--foreground);
  --color-card: var(--card);
  --color-card-foreground: var(--card-foreground);
  --color-popover: var(--popover);
  --color-popover-foreground: var(--popover-foreground);
  --color-muted: var(--muted);
  --color-muted-foreground: var(--muted-foreground);
  --color-border: var(--border);
  --color-input: var(--input);
  --color-ring: var(--ring);
  --color-primary: var(--primary);
  --color-primary-foreground: var(--primary-foreground);
  --color-secondary: var(--secondary);
  --color-secondary-foreground: var(--secondary-foreground);
  --color-accent: var(--accent);
  --color-accent-foreground: var(--accent-foreground);
  --color-destructive: var(--destructive);
  --color-destructive-foreground: var(--destructive-foreground);
  --color-success: var(--success);
  --color-success-foreground: var(--success-foreground);
  --color-warning: var(--warning);
  --color-warning-foreground: var(--warning-foreground);
  --radius-sm: calc(var(--radius) - 4px);
  --radius-md: calc(var(--radius) - 2px);
  --radius-lg: var(--radius);
  --radius-xl: calc(var(--radius) + 4px);
  --radius-2xl: calc(var(--radius) + 8px);
}

@layer base {
  body {
    @apply bg-background text-foreground antialiased;
  }
  h1, h2, h3, [id] {
    scroll-margin-top: 5rem;
  }
}
```

If the project already has shadcn sidebar or chart tokens, keep those variables. This sheet adds the missing accent, success, and warning keys. It does not delete tokens the repo already uses.

---

## Dark Mode

Use `next-themes` when it is already a dependency (`attribute="class"`, `defaultTheme="system"`, `enableSystem`). Do not add the script below in that case.

Otherwise store the string `"light"`, `"dark"`, or `"system"`. A missing key means system. The blocking script understands all three, which is also what `next-themes` stores.

```tsx
// app/layout.tsx — script is the first thing in <head>
<html lang="en" suppressHydrationWarning>
  <head>
    <script
      dangerouslySetInnerHTML={{
        __html: `(function(){try{var t=localStorage.getItem('theme');var systemDark=window.matchMedia('(prefers-color-scheme: dark)').matches;var dark=t==='dark'||(t!=='light'&&(t==='system'||!t)&&systemDark);if(dark){document.documentElement.classList.add('dark');document.documentElement.style.colorScheme='dark';}}catch(e){}})();`,
      }}
    />
  </head>
  <body>
    <ThemeProvider>{children}</ThemeProvider>
  </body>
</html>
```

```tsx
// components/theme-provider.tsx
"use client"

import * as React from "react"

type Theme = "light" | "dark" | "system"

interface ThemeContextValue {
  theme: Theme
  resolvedTheme: "light" | "dark"
  setTheme: (theme: Theme) => void
}

const ThemeContext = React.createContext<ThemeContextValue | undefined>(undefined)

function resolveTheme(theme: Theme) {
  if (theme === "system") {
    return window.matchMedia("(prefers-color-scheme: dark)").matches ? "dark" : "light"
  }
  return theme
}

function applyTheme(theme: Theme) {
  const active = resolveTheme(theme)
  document.documentElement.classList.toggle("dark", active === "dark")
  document.documentElement.style.colorScheme = active
  return active
}

export function ThemeProvider({ children }: { children: React.ReactNode }) {
  const [theme, setThemeState] = React.useState<Theme>("system")
  const [resolvedTheme, setResolvedTheme] = React.useState<"light" | "dark">("light")

  React.useEffect(() => {
    let stored: Theme = "system"
    try {
      const value = localStorage.getItem("theme")
      if (value === "light" || value === "dark" || value === "system") stored = value
    } catch {
      // localStorage can be unavailable (private mode); fall back to system.
    }
    setThemeState(stored)
    setResolvedTheme(applyTheme(stored))

    const media = window.matchMedia("(prefers-color-scheme: dark)")
    const onChange = () => {
      let current: string | null = "system"
      try {
        current = localStorage.getItem("theme")
      } catch {
        // ignore storage failures
      }
      if ((current ?? "system") === "system") {
        setResolvedTheme(applyTheme("system"))
      }
    }
    media.addEventListener("change", onChange)
    return () => media.removeEventListener("change", onChange)
  }, [])

  const setTheme = (next: Theme) => {
    setThemeState(next)
    try {
      localStorage.setItem("theme", next)
    } catch {
      // ignore storage failures; the theme still applies for this session.
    }
    setResolvedTheme(applyTheme(next))
  }

  return (
    <ThemeContext.Provider value={{ theme, resolvedTheme, setTheme }}>
      {children}
    </ThemeContext.Provider>
  )
}

export function useTheme() {
  const ctx = React.useContext(ThemeContext)
  if (!ctx) throw new Error("useTheme must be used inside ThemeProvider")
  return ctx
}
```

```tsx
// components/theme-toggle.tsx
"use client"

import { Laptop, Moon, Sun } from "lucide-react"
import { Button } from "@/components/ui/button"
import {
  DropdownMenu,
  DropdownMenuContent,
  DropdownMenuRadioGroup,
  DropdownMenuRadioItem,
  DropdownMenuTrigger,
} from "@/components/ui/dropdown-menu"
import { useTheme } from "@/components/theme-provider"

export function ThemeToggle() {
  const { theme, setTheme, resolvedTheme } = useTheme()

  return (
    <DropdownMenu>
      <DropdownMenuTrigger asChild>
        <Button variant="ghost" className="h-11 gap-2 rounded-lg px-3">
          {resolvedTheme === "dark" ? <Moon className="h-4 w-4" /> : <Sun className="h-4 w-4" />}
          <span>Theme</span>
        </Button>
      </DropdownMenuTrigger>
      <DropdownMenuContent align="end" className="rounded-xl">
        <DropdownMenuRadioGroup value={theme} onValueChange={(value) => setTheme(value as "light" | "dark" | "system")}>
          <DropdownMenuRadioItem value="light">
            <Sun className="mr-2 h-4 w-4" /> Light
          </DropdownMenuRadioItem>
          <DropdownMenuRadioItem value="dark">
            <Moon className="mr-2 h-4 w-4" /> Dark
          </DropdownMenuRadioItem>
          <DropdownMenuRadioItem value="system">
            <Laptop className="mr-2 h-4 w-4" /> Match system
          </DropdownMenuRadioItem>
        </DropdownMenuRadioGroup>
      </DropdownMenuContent>
    </DropdownMenu>
  )
}
```

The theme trigger keeps a visible text label (`"Theme"`) next to the icon so the control is not icon-only. Use `h-11` so the trigger clears 44px.

Screenshots on a dark canvas: `dark:brightness-95` or a second `<Image className="hidden dark:block" />` when you have a real dark capture. Focus rings: `focus-visible:ring-2 focus-visible:ring-ring focus-visible:ring-offset-2 focus-visible:ring-offset-background`.

---

## Heroes

The default for marketing and first-run screens is the image-led hero. Source the file as described in `design-language.md`, save it to `public/photos/`, then point `{heroPhoto.src}` at it.

### Image-led (default)

```css
/* app/globals.css */
@keyframes hero-settle { from { transform: scale(1.06); } to { transform: scale(1); } }
.hero-settle { animation: hero-settle 1.6s cubic-bezier(0.16, 1, 0.3, 1) both; }
@media (prefers-reduced-motion: reduce) { .hero-settle { animation: none; } }
```

```tsx
<section className="relative flex min-h-[88svh] items-end overflow-hidden">
  <Image src={heroPhoto.src} alt="" fill priority sizes="100vw" className="hero-settle object-cover object-center" />
  <div className="absolute inset-0 bg-[linear-gradient(to_top,rgb(12_10_9/0.85),rgb(12_10_9/0.55)_45%,rgb(12_10_9/0.15))]" />
  <div className="relative z-10 mx-auto w-full max-w-6xl px-4 pb-16 pt-32 text-white md:pb-24">
    <h1 className="max-w-2xl text-balance text-[clamp(2.25rem,1.5rem_+_3vw,3.75rem)] font-medium leading-[1.1] tracking-tight">
      {headline}
    </h1>
    <p className="mt-4 max-w-md text-pretty text-lg leading-relaxed">{subhead}</p>
    <Button size="lg" className="mt-8 h-12 w-full rounded-lg bg-white px-8 text-base font-medium text-stone-950 hover:bg-white/90 sm:w-auto sm:whitespace-nowrap">
      {primaryCta}
    </Button>
  </div>
</section>
```

Check contrast over the brightest part of the real photograph at 375px and 1440px.

### Glass header (optional, one per page)

```tsx
<header className="absolute inset-x-0 top-0 z-40 px-4 pt-4">
  <nav aria-label="Main" className="mx-auto flex max-w-6xl items-center justify-between rounded-xl border border-white/20 bg-stone-950/70 px-4 py-2 text-white supports-[backdrop-filter]:bg-stone-950/45 supports-[backdrop-filter]:backdrop-blur-md">
    {navContent}
  </nav>
</header>
```

### Type-led (words-first pages only)

```tsx
<section className="py-20 md:py-28">
  <div className="mx-auto grid max-w-6xl items-end gap-12 px-4 lg:grid-cols-12">
    <div className="lg:col-span-7">
      <h1 className="max-w-xl text-balance text-[clamp(2.25rem,1.5rem_+_3vw,3.75rem)] font-medium leading-[1.1] tracking-tight text-foreground">
        {headline}
      </h1>
      <p className="mt-6 max-w-md text-pretty text-lg leading-relaxed text-muted-foreground">
        {subhead}
      </p>
      <Button size="lg" className="mt-8 h-12 w-full rounded-lg px-8 text-base font-medium sm:w-auto sm:whitespace-nowrap">
        {primaryCta}
      </Button>
      <p className="mt-3 text-sm text-muted-foreground">{trustLine}</p>
    </div>
    <div className="border-t border-border pt-6 lg:col-span-4 lg:col-start-9 lg:border-l lg:border-t-0 lg:pl-8 lg:pt-0">
      <p className="text-sm text-muted-foreground">{proofLabel}</p>
      <p className="mt-2 text-pretty text-base leading-relaxed text-foreground">{proofLine}</p>
    </div>
  </div>
</section>
```

`{headline}` is two lines at most. `{subhead}` stays under 20 words. `{proofLabel}` and `{proofLine}` are facts (who it is for, what happens next). Omit `{trustLine}` when you do not have a promise you can keep. No eyebrow, no icon, no second button unless the page truly has a second action.

One `bg-muted` band may follow, with a single sentence in `max-w-xl`. The closing band is the only solid `bg-primary` surface.

### Split photograph

Use when a form must sit in the first viewport. On small screens the photograph comes first and the copy follows, full width. Without a usable photograph, use the type-led column.

```tsx
<section className="grid lg:min-h-[80vh] lg:grid-cols-2">
  <div className="relative min-h-[48vh] lg:min-h-0">
    <Image src={heroPhoto.src} alt="" fill priority sizes="(max-width: 1024px) 100vw, 50vw" className="object-cover object-center" />
  </div>
  <div className="flex items-center px-6 py-16 sm:px-10 lg:px-14">
    <div className="max-w-md">
      <h1 className="mb-4 text-balance text-[clamp(2.25rem,1.5rem_+_3vw,3.75rem)] font-bold leading-[1.1] tracking-tight text-foreground">
        {headline}
      </h1>
      <p className="mb-6 text-pretty text-lg leading-relaxed text-muted-foreground">{subhead}</p>
      <Button size="lg" className="h-12 w-full rounded-lg px-8 text-base font-medium sm:w-auto sm:whitespace-nowrap">
        {primaryCta}
      </Button>
    </div>
  </div>
</section>
```

### Product UI

Use when a screenshot of this product is already in the repo. Keep the header short and the frame directly under the CTA.

### Centered, with the product in view

```tsx
<section className="py-12 md:py-16">
  <div className="mx-auto max-w-5xl px-4 text-center">
    <h1 className="mx-auto mb-4 max-w-3xl text-balance text-[clamp(2.25rem,1.5rem_+_3vw,3.75rem)] font-bold leading-[1.1] tracking-tight text-foreground">
      {headline}
    </h1>
    <p className="mx-auto mb-6 max-w-xl text-pretty text-lg leading-relaxed text-muted-foreground">
      {subhead}
    </p>
    <div className="mb-3 flex flex-col justify-center gap-3 sm:flex-row">
      <Button size="lg" className="h-12 w-full rounded-lg px-8 text-base font-medium sm:w-auto sm:whitespace-nowrap">
        {primaryCta}
      </Button>
      <Button size="lg" variant="outline" className="h-12 w-full rounded-lg px-8 text-base font-medium sm:w-auto sm:whitespace-nowrap">
        {secondaryCta}
      </Button>
    </div>
    <p className="text-sm text-muted-foreground">{trustLine}</p>
    {/* p-2 (8px) + inner rounded-lg (8px) = outer rounded-2xl (16px) */}
    <div className="mt-8 rounded-2xl border border-border bg-card p-2 shadow-lg">
      <Image
        src={productShot.src}
        alt={productShot.alt}
        width={1200}
        height={680}
        priority
        sizes="(max-width: 768px) 100vw, 1024px"
        className="w-full rounded-lg object-cover object-top dark:brightness-95"
      />
    </div>
  </div>
</section>
```

`{subhead}` stays under 20 words. `{trustLine}` is a promise the product actually keeps, such as a real trial length. Omit it when you do not have one. A sentence-case category line above the headline is optional and appears at most once on the page. It is never `uppercase tracking-widest`.

For Variance 4–6, put the copy on the left and this same framed screenshot on the right. Same CTA and trust rules. The frame stays `rounded-2xl p-2` with an inner `rounded-lg` image.

---

## Feature Section

Default is a divided list, with no icons and no image. Use the figure below it when you have a sourced photograph or a real screenshot.

```tsx
<section className="border-t border-border py-16 md:py-24">
  <div className="mx-auto grid max-w-6xl gap-10 px-4 md:grid-cols-12">
    <h2 className="text-balance text-[clamp(1.5rem,1.25rem_+_1vw,2rem)] font-medium leading-tight tracking-tight text-foreground md:col-span-4">
      {featureTitle}
    </h2>
    <ul className="divide-y divide-border border-y border-border md:col-span-7 md:col-start-6">
      {features.map((feature) => (
        <li key={feature.title} className="py-5">
          <p className="font-medium text-foreground">{feature.title}</p>
          <p className="mt-1 text-pretty text-sm leading-relaxed text-muted-foreground">{feature.body}</p>
        </li>
      ))}
    </ul>
  </div>
</section>
```

Three to five rows. `{feature.title}` names the behavior. `{feature.body}` is one sentence.

### With a real file

Use this when `{featureShot.src}` is a sourced photograph or a real screenshot saved in the repo. Otherwise stop at the divided list.

```tsx
<section className="py-16 md:py-24">
  <div className="mx-auto grid max-w-6xl grid-cols-1 items-center gap-10 px-4 lg:grid-cols-12">
    <div className="lg:col-span-5">
      <h2 className="mb-4 text-balance text-[clamp(1.5rem,1.25rem_+_1vw,2rem)] font-bold leading-tight tracking-tight text-foreground">
        {featureTitle}
      </h2>
      <p className="text-pretty leading-relaxed text-muted-foreground">{featureBody}</p>
    </div>
    <div className="lg:col-span-7">
      <div className="rounded-2xl border border-border bg-muted/30 p-2 shadow-sm">
        <Image
          src={featureShot.src}
          alt={featureShot.alt}
          width={880}
          height={540}
          sizes="(max-width: 1024px) 100vw, 58vw"
          className="w-full rounded-lg object-cover"
        />
      </div>
    </div>
  </div>
</section>
```

`{featureTitle}` describes the behavior. It does not claim a measured improvement unless you have the measurement.

---

## Logo Row and Metrics

Render a logo row only when you have at least six real customer marks. Otherwise skip it. Logos are grayscale, `h-8`, `opacity-70`. Do not `dark:invert` a logo that is already light.

A metric is `{value}` plus `{scope}` from a source you can name (`"{value} {metricLabel}"`). Omit the strip when the number is a guess.

---

## Pricing

Usually three cards. One recommended tier gets `border-2 border-primary` and a `"Most popular"` badge. No scale, no glow, no hover lift. Shadow on hover is `hover:shadow-md` and `transition-shadow`.

Show the amount that will be charged. `monthlyWhenBilledAnnually` is the per-month equivalent. `annualTotal` is the invoice amount. Both are required when the annual toggle is on.

```tsx
<div className="mt-6">
  <div className="flex items-baseline gap-1">
    <span className="text-4xl font-bold tracking-tight text-foreground tabular-nums">
      ${annual ? tier.monthlyWhenBilledAnnually : tier.monthlyPrice}
    </span>
    <span className="text-sm text-muted-foreground">/month</span>
  </div>
  <p className="mt-1 text-sm text-muted-foreground tabular-nums">
    {annual ? `Billed annually at $${tier.annualTotal}` : "Billed monthly"}
  </p>
</div>
<ul className="mt-6 space-y-3 border-t border-border pt-6 text-sm">
  {tier.features.map((feature) => (
    <li
      key={feature.label}
      className={feature.included ? "flex items-start gap-2.5 text-foreground" : "flex items-start gap-2.5 text-muted-foreground"}
    >
      {feature.included ? (
        <Check className="mt-0.5 h-4 w-4 shrink-0 text-primary" />
      ) : (
        <Minus className="mt-0.5 h-4 w-4 shrink-0" />
      )}
      <span>{feature.label}</span>
    </li>
  ))}
</ul>
```

Each tier has its own CTA label (`tier.ctaLabel`). The recommended tier uses the default button. The others use `variant="outline"`. A trust line under the grid is a promise you can keep. A compliance phrase (`HIPAA`, `SOC 2`, `GDPR`) appears only when the product has that status.

---

## Testimonials

Omit the section until you have a real quote, a full name, and a role. The structure is a card, an optional rating with an accessible name (`Rated {score} out of 5`), the quote, and the attribution. Star icons use `fill-warning text-warning` and do not replace the text rating.

```tsx
<figure className="flex flex-col justify-between rounded-xl border border-border bg-card p-6">
  <blockquote className="text-pretty leading-relaxed text-foreground">{customerQuote}</blockquote>
  <figcaption className="mt-6 flex items-center gap-3 border-t border-border pt-4">
    <Image src={customerPhoto.src} alt="" width={40} height={40} className="h-10 w-10 rounded-full object-cover" />
    <div className="min-w-0">
      <p className="truncate text-sm font-medium text-foreground">{customerName}</p>
      <p className="truncate text-sm text-muted-foreground">{customerRole}</p>
    </div>
  </figcaption>
</figure>
```

---

## FAQ

Place it under pricing. shadcn's `AccordionItem` ships with `border-b`. Pass `border-b-0` so `cn()` clears that rule and the card border draws all four sides.

```tsx
<Accordion type="single" collapsible className="space-y-3">
  {faqs.map((item) => (
    <AccordionItem
      key={item.question}
      value={item.question}
      className="rounded-xl border border-border bg-card px-6 border-b-0"
    >
      <AccordionTrigger className="py-4 text-left text-base font-medium hover:no-underline">
        {item.question}
      </AccordionTrigger>
      <AccordionContent className="pb-4 text-pretty text-sm leading-relaxed text-muted-foreground">
        {item.answer}
      </AccordionContent>
    </AccordionItem>
  ))}
</Accordion>
```

---

## Closing CTA

One brand band. Text on the band is solid `text-primary-foreground` (the token already clears 4.5:1). Do not use `/80` or `/85`.

```tsx
<section className="py-16 md:py-24">
  <div className="mx-auto max-w-5xl px-4">
    <div className="rounded-2xl bg-primary px-8 py-14 text-center text-primary-foreground md:px-14 md:py-16">
      <h2 className="mx-auto mb-4 max-w-2xl text-balance text-[clamp(1.5rem,1.25rem_+_1vw,2.25rem)] font-bold leading-tight tracking-tight">
        {closingHeadline}
      </h2>
      <p className="mx-auto mb-8 max-w-xl text-pretty text-base">{closingBody}</p>
      <Button size="lg" className="h-12 w-full rounded-lg bg-background px-8 text-base font-medium text-foreground hover:bg-background/90 sm:w-auto sm:whitespace-nowrap">
        {primaryCta}
      </Button>
      <p className="mt-4 text-sm">{trustLine}</p>
    </div>
  </div>
</section>
```

Use the same `{primaryCta}` string as the hero.

---

## Auth

Email and password on sign-in. Extra questions wait until after signup. The "Forgot password?" control is at least 44px tall. The quote is a real customer or it is omitted. Place the form in one `max-w-md` column on the canvas. Use the split photograph when sign-in is the public entrance.

```tsx
<div className="space-y-1.5">
  <div className="flex items-center justify-between gap-3">
    <Label htmlFor="password">Password</Label>
    <Link href="/forgot-password" className="inline-flex min-h-11 items-center text-sm font-medium text-primary hover:underline">
      Forgot password?
    </Link>
  </div>
  <Input id="password" type="password" autoComplete="current-password" className="h-11 rounded-lg text-base md:text-sm" />
</div>
<Button type="submit" className="h-11 w-full rounded-lg font-medium">
  {signInLabel}
</Button>
```

`{signInLabel}` names the destination (`"Sign in to {productName}"`). Field errors render under the input in `text-sm text-destructive`.

---

## Onboarding

One decision per step. Show `Step {step} of {total}` with `tabular-nums` and a GPU-composited progress track. Back is always available. Optional steps offer "Skip for now". The last screen summarizes what was saved and has one CTA into the product.

```tsx
<div className="h-1.5 w-full overflow-hidden rounded-full bg-muted">
  <div
    className="h-full w-full origin-left bg-primary transition-transform duration-[480ms] ease-out"
    style={{ transform: `scaleX(${step / total})` }}
  />
</div>
```

---

## Dashboard

Sidebar labels are everyday words. The secondary group (Billing, Settings, Help) sits at the bottom. Mobile daily routes use a bottom tab bar with `pb-[env(safe-area-inset-bottom)]` and `min-h-11` targets.

A metric card names the period and the comparison. Values are slots.

```tsx
<Card className="rounded-xl border border-border p-6">
  <p className="text-sm font-medium text-muted-foreground">{metricLabel}</p>
  <p className="mt-2 text-3xl font-bold tracking-tight text-foreground tabular-nums">{metricValue}</p>
  <p className="mt-1 text-sm text-muted-foreground">
    <span className="font-medium text-success">{metricDelta}</span> {metricComparison}
  </p>
</Card>
```

Charts get a plain-language caption. Tables become stacked cards below `md`. The main column is `min-w-0` so wide tables do not force page scroll.

---

## Settings and Destructive Confirmation

Group fields into separate cards with headings. Save confirmation sits next to the Save button.

Deleting a workspace asks the person to type the workspace name. Cancel is focused when the dialog opens.

```tsx
const cancelRef = React.useRef<HTMLButtonElement>(null)
const [confirmation, setConfirmation] = React.useState("")
const canDelete = confirmation === workspaceName

<AlertDialog>
  <AlertDialogTrigger asChild>
    <Button variant="destructive" className="min-h-11 rounded-lg">Delete workspace</Button>
  </AlertDialogTrigger>
  <AlertDialogContent
    className="rounded-xl"
    onOpenAutoFocus={(event) => {
      event.preventDefault()
      cancelRef.current?.focus()
    }}
  >
    <AlertDialogHeader>
      <AlertDialogTitle>Delete {workspaceName}?</AlertDialogTitle>
      <AlertDialogDescription>
        This permanently removes the workspace and everything stored in it.
      </AlertDialogDescription>
    </AlertDialogHeader>
    <div className="space-y-1.5">
      <Label htmlFor="confirm-delete">Type {workspaceName} to confirm</Label>
      <Input id="confirm-delete" value={confirmation} onChange={(event) => setConfirmation(event.target.value)} className="h-11 rounded-lg text-base md:text-sm" />
    </div>
    <AlertDialogFooter>
      <AlertDialogCancel ref={cancelRef} className="min-h-11">Cancel</AlertDialogCancel>
      <AlertDialogAction
        disabled={!canDelete}
        className="min-h-11 bg-destructive text-destructive-foreground hover:bg-destructive/90"
      >
        Delete workspace permanently
      </AlertDialogAction>
    </AlertDialogFooter>
  </AlertDialogContent>
</AlertDialog>
```

---

## Branded Loader

```tsx
// app/loading.tsx
export default function Loading() {
  return (
    <div role="status" className="flex min-h-[50vh] items-center justify-center">
      <span aria-hidden="true" className="h-8 w-8 rounded-full border-2 border-muted border-t-primary motion-safe:animate-spin" />
      <span className="sr-only">Loading</span>
    </div>
  )
}
```

---

## Slide to Confirm

A native range input, so dragging, arrow keys, and screen readers work without a library. Rules for when to use it are in `interaction-language.md`.

```tsx
"use client"

import * as React from "react"

export function SlideToConfirm({ label, onConfirm }: { label: string; onConfirm: () => void }) {
  const [value, setValue] = React.useState(0)
  const done = React.useRef(false)
  const fromStart = React.useRef(false)

  function release(deliberate: boolean) {
    if (deliberate && value >= 95 && !done.current) {
      done.current = true
      setValue(100)
      onConfirm()
    } else if (!done.current) {
      setValue(0)
    }
  }

  return (
    <label className="block rounded-xl border border-input bg-muted p-3">
      <span className="block text-center text-sm font-medium text-foreground">{label}</span>
      <input
        type="range"
        min={0}
        max={100}
        step={5}
        value={value}
        onChange={(event) => {
          if (!done.current) setValue(Number(event.target.value))
        }}
        onPointerDown={(event) => {
          const box = event.currentTarget.getBoundingClientRect()
          fromStart.current = event.clientX - box.left < box.width * 0.2
        }}
        onPointerUp={() => release(fromStart.current)}
        onPointerCancel={() => !done.current && setValue(0)}
        onKeyDown={(event) => event.key === "Enter" && release(true)}
        aria-valuetext={value >= 95 ? "Ready. Release or press Enter to confirm" : `${value} percent`}
        className="mt-2 h-11 w-full cursor-grab accent-primary"
      />
      <span className="block text-center text-xs text-muted-foreground">Slide to the end, then release or press Enter</span>
    </label>
  )
}
```

If the action can fail, remount the control with a new `key` so the person can try again.

---

## Notices and Footer

- **Inline alert:** form-level errors, billing warnings, and recovery steps. Include an icon and a sentence. Color is not the only signal.
- **Toast:** one short sentence. Do not use a toast as the only confirmation of payment or the only form error.
- **Footer:** Product, Resources, Company, Legal. The newsletter field has a visible label. Social links have accessible names.

---

## Before You Edit an Existing Repo

1. `package.json` — Next.js version, Tailwind v3 or v4, animation plugin, form, icon, and toast packages.
2. `app/globals.css` and `app/layout.tsx` — fonts, tokens, and whether `next-themes` is already mounted.
3. `components/ui/*` — radius, button, card, and input classes. Change those once instead of overriding them on every call.
4. The route you are editing — labels, empty, loading, and error states.
5. `public/` — existing photographs, screenshots, and logos. Source a missing photograph; never invent a logo or a product screenshot.

## Quality Bar

- [ ] `--brand-hue` and `--neutral-hue` are the art direction for this product, not the example `162` / `75`, unless that green was chosen
- [ ] Tokens come from the sheet in this file, including accent, success, and warning
- [ ] Control borders use `--input` (3:1). Text on a brand fill is solid `text-primary-foreground`
- [ ] Every `{placeholder}` is a real fact, or the block was removed
- [ ] Every input has a visible label. Primary CTAs share one label and fit a 320px screen
- [ ] FAQ items clear the default `border-b`. Destructive confirm requires the typed name and focuses Cancel
- [ ] Checked from 320px to 1440px, in light and dark when dark mode exists
