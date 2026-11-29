# Implementation Patterns

Use this reference when building client-facing SaaS apps, landing pages, onboarding flows, pricing pages, auth surfaces, settings screens, or dashboards for non-technical users. Patterns target **Next.js App Router, Tailwind CSS, shadcn/ui, Radix UI, `lucide-react`, `react-hook-form`, `zod`, and `sonner`**, shaped for warmth, trust, and everyday clarity.

Adapt every pattern to the current repo rather than copying blindly. Preserve existing tokens, copy voice, and component APIs where they already work well.

---

## Package Stack Patterns

- **App framework:** Next.js App Router. Keep `(marketing)` layout (sticky marketing header + footer) separate from `(app)` layout (workspace sidebar + mobile bottom bar).
- **Styling:** Tailwind CSS with `clsx`, `tailwind-merge`, and `cn(...)`. Route all colors through CSS variables (`--background`, `--foreground`, `--primary`, `--card`, `--border`).
- **Component base:** shadcn/ui + Radix primitives. Extend `components/ui/*` before creating duplicate files.
- **Icons:** `lucide-react` for UI actions (or `@phosphor-icons/react` fill/duotone when warmth fits); `simple-icons` for official brand logos. Never mix icon families on one screen.
- **Images:** Next.js `<Image />` everywhere (`fill` + `sizes` for background images; explicit `width`/`height` or `aspect-*` for content images to keep CLS = 0). Never use raw `<img>` for primary user-facing media.
- **Forms:** `react-hook-form` + `zod` paired with shadcn `<Form>`, `<FormField>`, `<FormItem>`, `<FormLabel>`, `<FormMessage>`. Always render a visible `<FormLabel>` above every field.
- **Motion:** Native CSS transitions (`transition-[color,background-color,box-shadow] duration-200`) for hovers and simple reveals. Use `framer-motion` / `motion` only when already installed and genuinely needed for layout/exit orchestration.
- **Toasts:** `sonner` for nonblocking confirmations. Always pair form validation and critical server failures with inline alerts near the action.
- **Fonts:** Load via `next/font/google` or `next/font/local` with `display: "swap"` and explicit subsets. Prefer Plus Jakarta Sans, DM Sans, Manrope, Figtree, Outfit, or Instrument Serif over unconsidered Inter defaults.
- **Animation plugins:** `animate-in`, `fade-in-0`, `zoom-in-95` require `tailwindcss-animate` (Tailwind v3) or `tw-animate-css` (Tailwind v4). Verify `package.json` before using them; fall back to clean CSS transitions if absent.

---

## Semantic Token Setup Pattern (Light + Dark, OKLCH)

Use a 3-tier token flow in `app/globals.css`: primitive brand hues → semantic theme variables → component/utility classes. Tinted OKLCH neutrals ensure uniform perceived brightness and warmth in both light and dark modes without dead `#000000` black or cold `#808080` gray.

```css
/* app/globals.css (Tailwind v4 + shadcn semantic tokens) */
@import "tailwindcss";

:root {
  color-scheme: light;

  /* 1. Primitive brand hues (example: warm sage/forest clinic & client SaaS) */
  --brand-hue: 162;
  --neutral-hue: 75;

  /* 2. Semantic surface & ink tokens (60-30-10 rule) */
  --background: oklch(0.99 0.004 var(--neutral-hue));        /* 60% warm off-white canvas */
  --foreground: oklch(0.19 0.015 var(--neutral-hue));        /* Primary near-black ink */

  --card: oklch(1 0 0);                                      /* 30% elevated white card */
  --card-foreground: oklch(0.19 0.015 var(--neutral-hue));

  --popover: oklch(1 0 0);
  --popover-foreground: oklch(0.19 0.015 var(--neutral-hue));

  --muted: oklch(0.955 0.007 var(--neutral-hue));            /* Soft tinted band / skeleton */
  --muted-foreground: oklch(0.47 0.012 var(--neutral-hue));  /* >= 4.5:1 AA on background */

  --border: oklch(0.90 0.008 var(--neutral-hue));
  --input: oklch(0.88 0.009 var(--neutral-hue));
  --ring: oklch(0.50 0.13 var(--brand-hue));

  --primary: oklch(0.49 0.13 var(--brand-hue));              /* 10% primary brand accent */
  --primary-foreground: oklch(0.99 0.003 var(--brand-hue));

  --secondary: oklch(0.94 0.015 var(--brand-hue));
  --secondary-foreground: oklch(0.26 0.04 var(--brand-hue));

  /* Semantic state tokens */
  --destructive: oklch(0.55 0.20 25);
  --destructive-foreground: oklch(0.99 0 0);
  --success: oklch(0.53 0.15 150);
  --warning: oklch(0.68 0.16 70);

  /* Radii contract */
  --radius-control: 0.5rem;   /* 8px  -> rounded-lg */
  --radius-card: 0.75rem;     /* 12px -> rounded-xl */
  --radius-media: 1rem;       /* 16px -> rounded-2xl */
}

.dark,
[data-theme="dark"] {
  color-scheme: dark;

  /* Never pure #000000; deep tinted obsidian + stepped elevation */
  --background: oklch(0.145 0.01 var(--neutral-hue));
  --foreground: oklch(0.95 0.006 var(--neutral-hue));

  --card: oklch(0.185 0.011 var(--neutral-hue));             /* Elevated lighter surface */
  --card-foreground: oklch(0.95 0.006 var(--neutral-hue));

  --popover: oklch(0.22 0.012 var(--neutral-hue));
  --popover-foreground: oklch(0.95 0.006 var(--neutral-hue));

  --muted: oklch(0.23 0.01 var(--neutral-hue));
  --muted-foreground: oklch(0.71 0.01 var(--neutral-hue));   /* High-readability secondary ink */

  --border: oklch(1 0 0 / 0.11);                             /* Hairline highlight border */
  --input: oklch(1 0 0 / 0.15);
  --ring: oklch(0.66 0.13 var(--brand-hue));

  /* Desaturated & slightly brighter brand accent so it doesn't vibrate on dark slate */
  --primary: oklch(0.64 0.12 var(--brand-hue));
  --primary-foreground: oklch(0.14 0.02 var(--brand-hue));

  --secondary: oklch(0.25 0.02 var(--brand-hue));
  --secondary-foreground: oklch(0.92 0.02 var(--brand-hue));

  --destructive: oklch(0.63 0.18 25);
  --destructive-foreground: oklch(0.99 0 0);
  --success: oklch(0.66 0.14 150);
  --warning: oklch(0.75 0.14 75);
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
  --color-destructive: var(--destructive);
  --color-destructive-foreground: var(--destructive-foreground);
}

@layer base {
  body {
    @apply bg-background text-foreground antialiased;
  }
  /* Prevent sticky header covering anchored headings */
  h1, h2, h3, [id] {
    scroll-margin-top: 5rem;
  }
}
```

---

## Dark Mode Implementation Pattern

### 1. FOUC Prevention & Theme Provider (`app/layout.tsx` + `components/theme-provider.tsx`)

Prevent flash of unstyled light mode before React hydrates by applying `.dark` inline in `<head>` (or using `next-themes` with `suppressHydrationWarning` on `<html>`):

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

export function ThemeProvider({ children }: { children: React.ReactNode }) {
  const [theme, setThemeState] = React.useState<Theme>("system")
  const [resolvedTheme, setResolvedTheme] = React.useState<"light" | "dark">("light")

  React.useEffect(() => {
    const stored = (localStorage.getItem("theme") as Theme | null) ?? "system"
    setThemeState(stored)

    const media = window.matchMedia("(prefers-color-scheme: dark)")
    const apply = (next: Theme) => {
      const active = next === "system" ? (media.matches ? "dark" : "light") : next
      document.documentElement.classList.toggle("dark", active === "dark")
      document.documentElement.style.colorScheme = active
      setResolvedTheme(active)
    }

    apply(stored)
    const onChange = () => {
      if ((localStorage.getItem("theme") ?? "system") === "system") apply("system")
    }
    media.addEventListener("change", onChange)
    return () => media.removeEventListener("change", onChange)
  }, [])

  const setTheme = (next: Theme) => {
    setThemeState(next)
    if (next === "system") {
      localStorage.removeItem("theme")
    } else {
      localStorage.setItem("theme", next)
    }
    const systemDark = window.matchMedia("(prefers-color-scheme: dark)").matches
    const active = next === "system" ? (systemDark ? "dark" : "light") : next
    document.documentElement.classList.toggle("dark", active === "dark")
    document.documentElement.style.colorScheme = active
    setResolvedTheme(active)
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

Inline anti-FOUC script in `app/layout.tsx`:

```tsx
// app/layout.tsx
<html lang="en" suppressHydrationWarning>
  <head>
    <script
      dangerouslySetInnerHTML={{
        __html: `(function(){try{var t=localStorage.getItem('theme');var d=t==='dark'||(!t&&window.matchMedia('(prefers-color-scheme: dark)').matches);if(d){document.documentElement.classList.add('dark');document.documentElement.style.colorScheme='dark';}}catch(e){}})();`,
      }}
    />
  </head>
  <body>
    <ThemeProvider>{children}</ThemeProvider>
  </body>
</html>
```

### 2. Accessible Theme Toggle (`components/theme-toggle.tsx`)

```tsx
"use client"

import { Laptop, Moon, Sun } from "lucide-react"
import { Button } from "@/components/ui/button"
import {
  DropdownMenu,
  DropdownMenuContent,
  DropdownMenuItem,
  DropdownMenuTrigger,
} from "@/components/ui/dropdown-menu"
import { useTheme } from "@/components/theme-provider"

export function ThemeToggle() {
  const { setTheme, resolvedTheme } = useTheme()

  return (
    <DropdownMenu>
      <DropdownMenuTrigger asChild>
        <Button
          variant="ghost"
          size="icon"
          className="h-11 w-11 rounded-lg"
          aria-label="Switch color theme"
        >
          {resolvedTheme === "dark" ? (
            <Moon className="h-5 w-5" />
          ) : (
            <Sun className="h-5 w-5" />
          )}
        </Button>
      </DropdownMenuTrigger>
      <DropdownMenuContent align="end" className="rounded-xl">
        <DropdownMenuItem onClick={() => setTheme("light")}>
          <Sun className="mr-2 h-4 w-4" /> Light
        </DropdownMenuItem>
        <DropdownMenuItem onClick={() => setTheme("dark")}>
          <Moon className="mr-2 h-4 w-4" /> Dark
        </DropdownMenuItem>
        <DropdownMenuItem onClick={() => setTheme("system")}>
          <Laptop className="mr-2 h-4 w-4" /> Match system
        </DropdownMenuItem>
      </DropdownMenuContent>
    </DropdownMenu>
  )
}
```

### 3. Dark Mode Media & Elevation Rules

- **Screenshots:** Wrap product previews in `border border-border rounded-2xl overflow-hidden shadow-lg dark:shadow-black/30` and soften blinding white light-mode screenshots with `dark:brightness-90` or render `<Image className="dark:hidden" ... />` + `<Image className="hidden dark:block" ... />` for true dual-theme captures.
- **Overlays:** Increase dark overlay strength slightly in dark mode if blending into dark sections (`bg-stone-950/50 dark:bg-stone-950/65`).
- **Focus rings:** Always pair `focus-visible:ring-2 focus-visible:ring-ring focus-visible:ring-offset-2 focus-visible:ring-offset-background` so focus outlines read crisply against dark cards.

---

## Page and Section Patterns

### Hero Section — Without Background Image (Centered Proof)

Keep the headline <= 2 lines, subhead < 20 words, primary CTA single-line and outcome-named, and the entire core pitch visible above the fold on desktop.

```tsx
<section className="py-20 md:py-28 lg:py-32">
  <div className="container mx-auto max-w-5xl px-4 text-center">
    {/* Optional sentence-case category line — never uppercase tracking-widest */}
    <p className="mb-4 text-sm font-medium text-primary">
      Built for independent clinics
    </p>

    <h1 className="mx-auto mb-6 max-w-3xl text-balance text-4xl font-bold tracking-tight text-foreground md:text-5xl lg:text-6xl">
      Patient scheduling without the phone-tag chaos
    </h1>

    <p className="mx-auto mb-8 max-w-xl text-pretty text-lg leading-relaxed text-muted-foreground">
      Let patients book, reschedule, and confirm visits online while your front desk focuses on people in the room.
    </p>

    <div className="mb-4 flex flex-col justify-center gap-3 sm:flex-row">
      <Button size="lg" className="h-12 rounded-lg px-8 text-base font-medium whitespace-nowrap">
        Start your 14-day free trial
      </Button>
      <Button size="lg" variant="outline" className="h-12 rounded-lg px-8 text-base font-medium whitespace-nowrap">
        Watch a 2-minute walkthrough
      </Button>
    </div>

    <p className="text-xs text-muted-foreground">
      No credit card required · Free setup help · Cancel anytime
    </p>

    {/* Concentric outer frame: p-2 (8px) + inner rounded-lg (8px) = outer rounded-2xl (16px) */}
    <div className="mt-14 rounded-2xl border border-border bg-card p-2 shadow-lg dark:shadow-black/30">
      <Image
        src="/clinic-calendar-preview.png"
        alt="Weekly patient appointment schedule showing open slots and confirmed bookings"
        width={1200}
        height={680}
        priority
        sizes="(max-width: 768px) 100vw, 1024px"
        className="w-full rounded-lg object-cover dark:brightness-95"
      />
    </div>
  </div>
</section>
```

---

### Hero Section — Split-Screen (Text Left, Grounded Product Right)

Ideal for Variance `4–6` SaaS apps and B2B client tools where Z-pattern scanning pairs benefit copy on the left with immediate product proof on the right.

```tsx
<section className="py-16 md:py-24 lg:py-28">
  <div className="container mx-auto grid max-w-6xl grid-cols-1 items-center gap-12 px-4 lg:grid-cols-12">
    <div className="lg:col-span-6">
      <h1 className="mb-5 text-balance text-4xl font-bold tracking-tight text-foreground md:text-5xl">
        Send clear client invoices and get paid in two days
      </h1>
      <p className="mb-8 max-w-prose text-pretty text-lg leading-relaxed text-muted-foreground">
        Create itemized proposals, turn approved work into one-click invoices, and track every payment without accounting spreadsheets.
      </p>
      <div className="mb-4 flex flex-col gap-3 sm:flex-row">
        <Button size="lg" className="h-12 rounded-lg px-7 text-base font-medium whitespace-nowrap">
          Create your first invoice free
        </Button>
        <Button size="lg" variant="ghost" className="h-12 rounded-lg px-6 text-base whitespace-nowrap">
          Explore sample portal
        </Button>
      </div>
      <p className="text-xs text-muted-foreground">
        Free for up to 5 active clients · Card and bank transfers included
      </p>
    </div>

    <div className="lg:col-span-6">
      <div className="rounded-2xl border border-border bg-muted/40 p-2 shadow-lg dark:shadow-black/30">
        <Image
          src="/invoice-builder-preview.png"
          alt="Invoice editor with itemized line items and one-click payment button"
          width={960}
          height={720}
          priority
          sizes="(max-width: 1024px) 100vw, 50vw"
          className="w-full rounded-lg border border-border/50 object-cover"
        />
      </div>
    </div>
  </div>
</section>
```

---

### Hero Section — With Background Image (Editorial Photography)

```tsx
<section className="relative flex min-h-[82vh] items-center overflow-hidden">
  <Image
    src="/bakery-counter-hero.jpg"
    alt=""
    fill
    priority
    sizes="100vw"
    className="object-cover object-center md:object-right"
  />
  {/* Directional gradient protects left-aligned copy while keeping photography vivid on the right */}
  <div className="absolute inset-0 bg-linear-to-r from-stone-950/85 via-stone-950/60 to-stone-950/25" />

  <div className="container relative z-10 mx-auto max-w-6xl px-4 py-24 text-white">
    <div className="max-w-xl">
      <h1 className="mb-5 text-balance text-4xl font-bold tracking-tight md:text-5xl lg:text-6xl">
        Order wholesale bread before 6 PM for sunrise delivery
      </h1>
      <p className="mb-8 text-pretty text-lg leading-relaxed text-white/85">
        Built for local cafes, hotels, and restaurants that need standing orders without late-night voicemails.
      </p>
      <div className="mb-4 flex flex-col gap-3 sm:flex-row">
        <Button size="lg" className="h-12 rounded-lg bg-white px-8 text-base font-medium text-stone-950 hover:bg-white/90">
          Set up a wholesale account
        </Button>
        <Button size="lg" variant="outline" className="h-12 rounded-lg border-white/40 bg-transparent px-7 text-base text-white hover:bg-white/15">
          View seasonal menu
        </Button>
      </div>
      <p className="text-xs text-white/75">
        Delivering across Greater Portland 7 days a week
      </p>
    </div>
  </div>
</section>
```

---

### Hero Section — Video Background & Tasteful Atmospheric Gradient

- **Video background:** Always supply a `poster` image, `autoPlay muted loop playsInline`, dark contrast overlay, and swap to the static `poster` `<Image>` when `prefers-reduced-motion: reduce` is enabled.
- **Atmospheric gradient hero (no photography):** Use at most one gentle radial wash behind the hero (`bg-[radial-gradient(ellipse_at_top,var(--color-secondary)_0%,transparent_70%)]`), never neon purple orbs or rotating `conic-gradient` blobs. Wrap any subtle drift keyframe in `@media (prefers-reduced-motion: no-preference)`.

---

### Feature Section — Alternating Rhythm (Not Only Identical Icon Cards)

Do not repeat the same 3-column icon grid three times down a page. Pair one crisp 3- or 6-card capability grid with an alternating screenshot spotlight section (text left / product right, then product left / text right):

```tsx
{/* Alternating product spotlight */}
<section className="py-16 md:py-24">
  <div className="container mx-auto max-w-6xl space-y-20 px-4">
    <div className="grid grid-cols-1 items-center gap-10 lg:grid-cols-12">
      <div className="lg:col-span-5">
        <h2 className="mb-4 text-balance text-2xl font-bold tracking-tight text-foreground md:text-3xl">
          Automatic appointment reminders that cut no-shows in half
        </h2>
        <p className="text-pretty leading-relaxed text-muted-foreground">
          Clients receive a polite text 24 hours ahead with a single link to confirm or move their slot — no app download or login needed.
        </p>
      </div>
      <div className="lg:col-span-7">
        <div className="rounded-2xl border border-border bg-muted/30 p-2 shadow-sm">
          <Image
            src="/sms-reminder-flow.png"
            alt="SMS confirmation thread showing client confirming Tuesday 10 AM visit"
            width={880}
            height={540}
            loading="lazy"
            sizes="(max-width: 1024px) 100vw, 58vw"
            className="w-full rounded-lg object-cover"
          />
        </div>
      </div>
    </div>
  </div>
</section>
```

---

### Logo Cloud, Social Proof & Contextual Metrics

- **Logo grid:** Grayscale at consistent height (`h-7` to `h-9`), minimum 6 real customer logos (if fewer than 6, show a single clean inline quote or text attribution instead). Hover gently lifts opacity (`opacity-60 hover:opacity-100 transition-opacity duration-200`).
- **Marquee strip (many logos):** Duplicate tracks for seamless CSS scroll and **always** add `motion-reduce:animate-none motion-reduce:flex-wrap` so reduced-motion users get a clean static grid.
- **Metrics strip:** Always pair `tabular-nums` numbers with concrete scope and source — never generic `99.9% uptime` badges.

```tsx
<section className="border-y border-border/60 bg-muted/30 py-12">
  <div className="container mx-auto max-w-5xl px-4">
    <p className="mb-8 text-center text-sm text-muted-foreground">
      Trusted by 420+ family dental and physical therapy clinics across North America
    </p>
    <div className="grid grid-cols-2 items-center justify-items-center gap-8 sm:grid-cols-3 md:grid-cols-6">
      {partnerLogos.map((logo) => (
        <Image
          key={logo.name}
          src={logo.src}
          alt={logo.name}
          width={120}
          height={36}
          className="h-8 w-auto object-contain opacity-65 grayscale transition-opacity duration-200 hover:opacity-100 dark:invert"
        />
      ))}
    </div>
  </div>
</section>
```

---

### Pricing Table (Max 3 Tiers, Von Restorff Isolation)

- Maximum 3 cards. One clearly isolated recommended plan (`border-2 border-primary` + `"Most popular"` pill — **no** scale-up, **no** glow, **no** hover lift).
- Format all prices with `tabular-nums`, show billing cadence and explicit annual savings, use checkmarks for included items and muted dashes (never red X marks) for omitted ones, and write tier-specific CTA labels.

```tsx
<section id="pricing" className="py-16 md:py-24">
  <div className="container mx-auto max-w-5xl px-4">
    <div className="mb-12 text-center">
      <h2 className="mb-3 text-balance text-3xl font-bold tracking-tight md:text-4xl">
        Straightforward pricing as your practice grows
      </h2>
      <p className="mx-auto max-w-xl text-pretty text-muted-foreground">
        Start free for 14 days. Every plan includes unlimited reminders and live phone support.
      </p>
      {/* Billing toggle (Monthly / Annual) */}
      <div className="mt-6 inline-flex items-center gap-1 rounded-lg border border-border bg-muted/50 p-1">
        <button
          type="button"
          onClick={() => setAnnual(false)}
          className={cn(
            "min-h-10 rounded-md px-4 text-sm font-medium transition-colors",
            !annual ? "bg-card text-foreground shadow-sm" : "text-muted-foreground hover:text-foreground"
          )}
        >
          Monthly
        </button>
        <button
          type="button"
          onClick={() => setAnnual(true)}
          className={cn(
            "min-h-10 rounded-md px-4 text-sm font-medium transition-colors",
            annual ? "bg-card text-foreground shadow-sm" : "text-muted-foreground hover:text-foreground"
          )}
        >
          Annual <span className="ml-1 text-xs font-semibold text-primary">Save 20%</span>
        </button>
      </div>
    </div>

    <div className="grid grid-cols-1 items-start gap-6 md:grid-cols-3">
      {tiers.map((tier) => (
        <Card
          key={tier.name}
          className={cn(
            "relative flex flex-col rounded-xl p-8 transition-shadow duration-200 hover:shadow-md",
            tier.recommended ? "border-2 border-primary" : "border border-border"
          )}
        >
          {tier.recommended && (
            <span className="absolute -top-3 left-1/2 -translate-x-1/2 rounded-full bg-primary px-3 py-0.5 text-xs font-medium text-primary-foreground">
              Most popular
            </span>
          )}
          <h3 className="text-lg font-semibold text-foreground">{tier.name}</h3>
          <p className="mt-1 text-sm text-muted-foreground">{tier.summary}</p>
          <div className="mt-6 flex items-baseline gap-1">
            <span className="text-4xl font-bold tracking-tight tabular-nums text-foreground">
              ${annual ? tier.annualPrice : tier.monthlyPrice}
            </span>
            <span className="text-sm text-muted-foreground">/month</span>
          </div>
          <Button
            variant={tier.recommended ? "default" : "outline"}
            className="mt-6 h-11 w-full rounded-lg font-medium"
          >
            {tier.ctaLabel}
          </Button>
          <ul className="mt-6 space-y-3 border-t border-border pt-6 text-sm">
            {tier.features.map((feat) => (
              <li key={feat} className="flex items-start gap-2.5 text-foreground">
                <Check className="mt-0.5 h-4 w-4 shrink-0 text-primary" />
                <span>{feat}</span>
              </li>
            ))}
          </ul>
        </Card>
      ))}
    </div>

    <p className="mt-8 text-center text-sm text-muted-foreground">
      All plans include a 14-day free trial · No credit card required · Cancel with one click
    </p>
  </div>
</section>
```

---

### Testimonials and Social Proof

Never invent placeholder names or generic praise. Quote concrete before/after results, show full name + role + company, and link reviews to verified sources when available.

```tsx
<Card className="flex flex-col justify-between rounded-xl border border-border p-6">
  <div>
    <div className="mb-3 flex gap-1" aria-label="Rated 5 out of 5 stars">
      {[1, 2, 3, 4, 5].map((n) => (
        <Star key={n} className="h-4 w-4 fill-amber-400 text-amber-400" />
      ))}
    </div>
    <p className="text-pretty leading-relaxed text-foreground">
      “We cut missed physical therapy appointments from 14 a week down to 2 within our first month, and front-desk calls dropped by half.”
    </p>
  </div>
  <div className="mt-6 flex items-center gap-3 border-t border-border/60 pt-4">
    <Image
      src="/customers/elena-morales.jpg"
      alt="Elena Morales, Practice Manager at Harbor Physical Therapy"
      width={40}
      height={40}
      className="h-10 w-10 rounded-full object-cover"
    />
    <div className="min-w-0">
      <p className="truncate text-sm font-medium text-foreground">Elena Morales</p>
      <p className="truncate text-xs text-muted-foreground">Practice Manager, Harbor Physical Therapy</p>
    </div>
  </div>
</Card>
```

---

### FAQ Section Pattern

Place directly beneath pricing to answer purchase hesitations before visitors bounce. Use shadcn `Accordion`.

```tsx
<section id="faq" className="bg-muted/30 py-16 md:py-24">
  <div className="container mx-auto max-w-3xl px-4">
    <h2 className="mb-10 text-center text-balance text-3xl font-bold tracking-tight">
      Common questions before starting
    </h2>
    <Accordion type="single" collapsible className="space-y-3">
      {faqs.map((item, idx) => (
        <AccordionItem
          key={item.q}
          value={`item-${idx}`}
          className="rounded-xl border border-border bg-card px-6"
        >
          <AccordionTrigger className="py-4 text-left text-base font-medium hover:no-underline">
            {item.q}
          </AccordionTrigger>
          <AccordionContent className="pb-4 text-pretty text-sm leading-relaxed text-muted-foreground">
            {item.a}
          </AccordionContent>
        </AccordionItem>
      ))}
    </Accordion>
  </div>
</section>
```

---

### CTA Band / Final Conversion Section

One high-contrast brand band near the end of marketing pages, reinforced by trust micro-copy.

```tsx
<section className="py-16 md:py-24">
  <div className="container mx-auto max-w-5xl px-4">
    <div className="rounded-2xl bg-primary px-8 py-14 text-center text-primary-foreground md:px-14 md:py-20">
      <h2 className="mx-auto mb-4 max-w-2xl text-balance text-3xl font-bold tracking-tight md:text-4xl">
        Give your clients a smoother booking experience this week
      </h2>
      <p className="mx-auto mb-8 max-w-xl text-pretty text-base text-primary-foreground/85">
        Import your existing schedule in 10 minutes with free guided onboarding from our team.
      </p>
      <div className="flex flex-col justify-center gap-3 sm:flex-row">
        <Button
          size="lg"
          className="h-12 rounded-lg bg-white px-8 text-base font-medium text-stone-950 hover:bg-white/90"
        >
          Start your 14-day free trial
        </Button>
        <Button
          size="lg"
          variant="outline"
          className="h-12 rounded-lg border-primary-foreground/35 bg-transparent px-7 text-base text-primary-foreground hover:bg-primary-foreground/10"
        >
          Talk with our team
        </Button>
      </div>
      <p className="mt-4 text-xs text-primary-foreground/80">
        No credit card required · Cancel anytime · HIPAA-ready plans available
      </p>
    </div>
  </div>
</section>
```

---

### Auth Surface (Split-Screen With Visible Labels & Recovery)

Keep forms minimal (email + password for sign-in; move extra onboarding questions post-signup). Always render visible `<Label htmlFor="...">`, clear plain-language inline validation, and forgot-password recovery.

```tsx
<div className="grid min-h-screen grid-cols-1 lg:grid-cols-2">
  <div className="relative hidden bg-stone-900 lg:flex">
    <Image src="/auth-studio.jpg" alt="" fill sizes="50vw" className="object-cover" />
    <div className="absolute inset-0 bg-stone-950/55" />
    <div className="relative z-10 flex flex-col justify-between p-12 text-white">
      <BrandLogo className="text-white" />
      <blockquote className="max-w-md text-pretty text-base leading-relaxed text-white/90">
        “Our front desk saves at least eight hours every week since moving client check-ins here.”
        <footer className="mt-3 text-sm text-white/70">Dr. David Kim · Oakridge Dental</footer>
      </blockquote>
    </div>
  </div>

  <div className="flex items-center justify-center bg-background p-6 sm:p-10">
    <div className="w-full max-w-sm">
      <div className="mb-8">
        <h1 className="text-2xl font-bold tracking-tight text-foreground">Welcome back</h1>
        <p className="mt-1 text-sm text-muted-foreground">Sign in to manage your clinic schedule</p>
      </div>

      {/* Form uses react-hook-form + zod + FormLabel */}
      <form className="space-y-4">
        <div className="space-y-1.5">
          <Label htmlFor="email">Work email</Label>
          <Input id="email" type="email" autoComplete="email" className="h-11 rounded-lg text-base md:text-sm" />
        </div>
        <div className="space-y-1.5">
          <div className="flex items-center justify-between">
            <Label htmlFor="password">Password</Label>
            <Link href="/forgot-password" className="text-xs font-medium text-primary hover:underline">
              Forgot password?
            </Link>
          </div>
          <Input id="password" type="password" autoComplete="current-password" className="h-11 rounded-lg text-base md:text-sm" />
        </div>
        <Button type="submit" className="h-11 w-full rounded-lg font-medium">
          Sign in to your clinic
        </Button>
      </form>
    </div>
  </div>
</div>
```

---

### Onboarding Flow (One Decision Per Step)

- Display clear step progress (`Step 2 of 4`) + smooth progress bar (`transition-all duration-500 ease-out`).
- Always provide **Back**, clear **Skip for now** on optional steps, and an arrival completion screen summarizing what was configured.

```tsx
<div className="flex min-h-screen flex-col bg-background">
  <header className="border-b border-border px-6 py-4">
    <div className="mx-auto flex max-w-xl items-center justify-between">
      <BrandLogo />
      <span className="text-sm font-medium tabular-nums text-muted-foreground">
        Step {step} of {total}
      </span>
    </div>
    <Progress value={(step / total) * 100} className="mx-auto mt-3 h-1.5 max-w-xl" />
  </header>

  <main className="flex flex-1 items-center justify-center p-6 sm:p-8">
    <div className="w-full max-w-md">
      <h1 className="mb-2 text-2xl font-bold tracking-tight text-foreground">{currentStep.title}</h1>
      <p className="mb-8 text-pretty text-sm leading-relaxed text-muted-foreground">
        {currentStep.description}
      </p>
      {/* Single decision form or option cards */}
    </div>
  </main>

  <footer className="border-t border-border bg-card px-6 py-4">
    <div className="mx-auto flex max-w-xl items-center justify-between gap-3">
      <Button variant="ghost" onClick={goBack} disabled={step === 1} className="min-h-11">
        Back
      </Button>
      <div className="flex items-center gap-2">
        {currentStep.optional && (
          <Button variant="ghost" onClick={skipStep} className="min-h-11 text-muted-foreground">
            Skip for now
          </Button>
        )}
        <Button onClick={goNext} className="min-h-11 rounded-lg px-6">
          {step === total ? "Open your workspace" : "Save and continue"}
        </Button>
      </div>
    </div>
  </footer>
</div>
```

---

### Dashboard Shell for Non-Technical Users

- **Sidebar:** 5–7 top-level routes in plain human words (`Appointments`, `Clients`, `Invoices`, `Messages`), collapsible secondary group (`Billing`, `Settings`, `Help`), clear active route indicator. Always `min-w-0` on main flex child so long tables truncate cleanly instead of overflowing.
- **Top bar:** Clean page title, debounced search input, notification bell, user menu + Theme toggle.
- **KPI cards:** Always include context (`Revenue this month` + `+8% from last month`), formatted with `tabular-nums`.
- **Charts:** Always include a plain-language caption summarizing what the chart shows and helpful hover tooltips.
- **Mobile bottom tab bar:** Anchor the 4 primary routes along the bottom edge with `pb-[env(safe-area-inset-bottom)]` and `min-h-11` targets so mobile users never hunt inside a hamburger menu for daily actions.
- **Data tables:** Sortable column headers, search/filter bar, pagination, and responsive **card-list view on mobile (`md:hidden` cards, `hidden md:block` table)** so there is never page-level horizontal scroll.

```tsx
{/* Metric card with context + tabular-nums */}
<Card className="rounded-xl border border-border p-6">
  <div className="flex items-center justify-between pb-2">
    <span className="text-sm font-medium text-muted-foreground">Collected this month</span>
    <TrendingUp className="h-4 w-4 text-muted-foreground" />
  </div>
  <div className="text-3xl font-bold tracking-tight tabular-nums text-foreground">$12,340</div>
  <p className="mt-1 text-xs text-muted-foreground">
    <span className="font-medium text-emerald-600 dark:text-emerald-400">+8%</span> compared to last month
  </p>
</Card>

{/* Mobile-first bottom tab bar for core routes */}
<nav
  aria-label="Primary mobile navigation"
  className="fixed inset-x-0 bottom-0 z-40 border-t border-border bg-card/95 backdrop-blur-sm pb-[env(safe-area-inset-bottom)] md:hidden"
>
  <ul className="grid grid-cols-4">
    {mobileTabs.map((tab) => (
      <li key={tab.href}>
        <Link
          href={tab.href}
          className={cn(
            "flex min-h-14 flex-col items-center justify-center gap-1 text-xs font-medium transition-colors",
            tab.active ? "text-primary" : "text-muted-foreground hover:text-foreground"
          )}
        >
          <tab.Icon className="h-5 w-5" />
          <span>{tab.label}</span>
        </Link>
      </li>
    ))}
  </ul>
</nav>
```

---

### Settings Page Pattern (Grouped Sections + Safe Destructive Zone)

- Group fields into calm, independent cards (`Profile details`, `Appointment notifications`, `Appearance`).
- Show inline `"Saved"` feedback directly next to the Submit button so the user sees immediate reassurance without hunting for a toast.
- Isolate destructive actions inside a dedicated `"Close account"` card behind an explicit `AlertDialog` requiring typed confirmation.

```tsx
<div className="mx-auto max-w-2xl space-y-8">
  <Card className="rounded-xl border border-border p-6 sm:p-8">
    <h2 className="text-lg font-semibold text-foreground">Clinic profile</h2>
    <p className="mt-1 text-sm text-muted-foreground">
      Shown on client reminders, booking links, and paid receipts.
    </p>
    <form className="mt-6 space-y-4">
      <div className="space-y-1.5">
        <Label htmlFor="clinic-name">Clinic display name</Label>
        <Input id="clinic-name" defaultValue="Harbor Physical Therapy" className="h-11 rounded-lg" />
      </div>
      <div className="flex items-center gap-3 pt-2">
        <Button type="submit" className="min-h-11 rounded-lg px-5">Save changes</Button>
        {saved && (
          <span className="inline-flex items-center gap-1.5 text-sm font-medium text-emerald-600 dark:text-emerald-400">
            <CheckCircle className="h-4 w-4" /> Changes saved
          </span>
        )}
      </div>
    </form>
  </Card>

  <Card className="rounded-xl border border-destructive/40 bg-destructive/5 p-6 sm:p-8">
    <h2 className="text-lg font-semibold text-destructive">Delete clinic workspace</h2>
    <p className="mt-1 text-sm text-muted-foreground">
      Permanently deletes your schedule, client records, and billing history. This action cannot be undone.
    </p>
    <AlertDialog>
      <AlertDialogTrigger asChild>
        <Button variant="destructive" className="mt-4 min-h-11 rounded-lg">
          Delete workspace
        </Button>
      </AlertDialogTrigger>
      <AlertDialogContent className="rounded-xl">
        <AlertDialogHeader>
          <AlertDialogTitle>Delete Harbor Physical Therapy?</AlertDialogTitle>
          <AlertDialogDescription>
            All 420 client profiles and upcoming appointments will be permanently removed.
          </AlertDialogDescription>
        </AlertDialogHeader>
        <AlertDialogFooter>
          <AlertDialogCancel className="min-h-11">Cancel</AlertDialogCancel>
          <AlertDialogAction className="min-h-11 bg-destructive text-destructive-foreground hover:bg-destructive/90">
            Delete workspace permanently
          </AlertDialogAction>
        </AlertDialogFooter>
      </AlertDialogContent>
    </AlertDialog>
  </Card>
</div>
```

---

### Notification, Alert & Footer Patterns

- **Inline Callouts (`Alert`):** Reserve for inline form-level errors, billing warnings, or onboarding tips. Pair an appropriate icon + calm plain-English explanation + next step — never use color alone.
- **Toasts (`sonner`):** Mount `<Toaster position="bottom-right" richColors closeButton />` inside the root layout. Never use toasts alone for payment confirmation or form validation errors.
- **Footer:** Multi-column layout (`Product`, `Resources`, `Company`, `Legal`), clear newsletter signup with a visible `<Label htmlFor="newsletter-email">` and inline confirmation, social links using `simple-icons` or accessible labels, cleanly stacked on mobile.

---

## Visual Patterns That Work

- **Alternating section surfaces:** `bg-background` → `bg-muted/35` → `bg-background` → `bg-primary` (final CTA band).
- **Split-screen auth:** Real environment photo + authentic customer quote alongside a quiet, focused sign-in card.
- **Feature + screenshot alternation:** Text left / screenshot right, followed by screenshot left / text right.
- **Sticky mobile bottom CTA on marketing pages:** Keeps the main conversion action one thumb-tap away on long mobile scrolls.

---

## Source-Mining Checklist

Before editing any existing client repository, inspect:

1. `package.json` — Next.js version, Tailwind v3 vs v4, `tailwindcss-animate` vs `tw-animate-css`, form/icon/toast packages.
2. `app/layout.tsx` and `app/globals.css` — font setup (`next/font`), CSS variable token system, dark mode strategy.
3. `components/ui/*` — existing radius, shadow, button, card, and input contracts.
4. `app/page.tsx`, `app/(auth)/`, `app/(dashboard)/` — current page structure, labels, empty/loading/error states.
5. `public/` — authentic product screenshots or brand assets already available.

---

## Quality Bar

Every completed pass must verify:

- [ ] 3-tier semantic tokens used throughout — no raw hex values or mismatched dark-mode colors
- [ ] Visible `<label>` above every form control — zero placeholder-only fields
- [ ] Single-line, Verb + Noun CTAs with consistent action intent and nearby trust copy
- [ ] Loading skeletons, encouraging empty states, plain-language error states, and near-action success feedback
- [ ] Concentric border radii and optical alignment respected across cards and media frames
- [ ] Responsive verification from 320px to 1440px (no horizontal overflow, 44×44px touch targets) and light/dark contrast checked via browser inspection
