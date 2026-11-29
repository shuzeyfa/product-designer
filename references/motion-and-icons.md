# Motion and Icons Reference

Use this reference before adding transitions, loaders, hover feedback, page reveals, celebration states, sound cues, icons, or illustrations to a client-facing or consumer web product.

---

## Motion Intensity Dial Integration (1–10)

Calibrate animation scope directly to the **Motion Intensity dial** chosen in `SKILL.md`:

- **1–2 · Quiet (CSS Transitions Only):** Hover color/shadow transitions (`150ms ease-out`), `:active` tactile press, `focus-visible` rings, `animate-pulse` skeletons, inline save checkmarks. **Zero scroll reveals, zero route entrance animations.** Best for healthcare, finance, legal, and high-frequency daily tools.
- **3–5 · Breathing (Default Client SaaS):** Everything in Quiet + gentle marketing scroll reveals (`20px` Y translate, `450–500ms ease-out`, `once: true`, stagger capped at 6 items), smooth onboarding step cross-fades (`240ms`), and milestone completion celebration (onboarding complete / first checkout).
- **6–10 · Cinematic (Brand Launch & Editorial Only):** Everything in Breathing + Next.js View Transitions, shared-element layout motion, subtle parallax hero photography (`15–20%` speed delta), and low-opacity ambient hero gradient drift (`10s ease-in-out`).

**Hard App-Interior Invariant:** Regardless of how high the Motion Intensity dial is set for the marketing landing page, **logged-in app interiors (dashboards, tables, drawers, forms, settings) ALWAYS operate at Quiet (1–2)** (`0–120ms` route transitions, zero scroll reveals). Daily users perceive decorative entrance animations as sluggish latency.

---

## Motion Philosophy & Physics Rules

Motion exists to **orient**, **confirm**, or occasionally **celebrate** — never to show off.

Before keeping any animation, ask:
1. **Does it orient the user?** (shows where a drawer opened from or what state changed)
2. **Does it confirm an action?** (tactile button press, checkmark appearing after saving)
3. **Does it celebrate a meaningful milestone?** (onboarding finished, first client added, subscription active)

If all three answers are no, delete the animation.

### Physics & Easing Discipline

- **Never use `ease-in` for UI entrances.** `ease-in` starts sluggishly and speeds up abruptly at the end, making controls feel unresponsive. Always use **`ease-out`** (`cubic-bezier(0.16, 1, 0.3, 1)` or `ease-out`) for elements entering the viewport or opening (`Dialog`, `Dropdown`, `Drawer`), so motion starts snappily and settles smoothly.
- **Never animate from `scale(0)`.** Real objects do not materialize from a mathematical zero point. Start popovers, tooltips, and dialogs from **`scale(0.94)` to `scale(0.97)`** paired with `opacity: 0`.
- **Anchor `transform-origin` to the trigger.** Dropdowns and popovers should scale outward from the button corner that opened them (`origin-top-right`, Radix `--radix-popover-content-transform-origin`), never floating out of the center of the screen.
- **The 300ms responsiveness rule:** Micro-interactions, button feedback, dropdowns, and dialogs stay **under 300ms** (`120–240ms`). Only marketing scroll reveals (`450–550ms`) and completion celebrations run longer.
- **Interruptible motion:** Never lock UI clicks until a closing or switching animation finishes. Transitions must reverse cleanly mid-flight if the user clicks again.
- **One intentional animation per viewport:** Never make cards, badges, headlines, and background gradients compete simultaneously.

---

## Motion Anti-Patterns — Never Ship

- **Scroll-triggered fade-ins above the fold.** The hero headline, subhead, CTA, and hero image must be immediately painted (`opacity: 1`) on load — zero entrance delay blocking LCP.
- **Layout-shifting card hover lifts (`hover:scale-105`, `hover:-translate-y-1`).** Shifting pricing cards or feature tiles under the pointer feels jittery and gimmicky. Use `hover:shadow-md` or `hover:border-primary/40` instead.
- **Uniform `transition-all`.** Animating `all` accidentally transitions widths, paddings, and dark-mode theme switches unexpectedly. Always specify properties (`transition-[background-color,box-shadow,transform]`).
- **Slow stagger waves (`150ms+` per item).** Six cards at 150ms delay leave the last card invisible for 900ms+. Cap staggers at `50–60ms` and cap step count at `6` items.
- **Typewriter headlines and infinite spinning decorative icons.** Slows reading and triggers visual fatigue.
- **Animating layout properties (`width`, `height`, `top`, `left`, `padding`, `margin`).** Forces expensive main-thread reflows on every frame. Animate **`transform` and `opacity` only**.
- **Replaying onboarding/welcome celebrations on every back-navigation.** Play milestone celebrations once per session/completion state.

---

## Timing Reference

| Interaction | Duration | Easing | Motion Dial |
|---|---|---|---|
| Button `:active` press (`scale-[0.98]`) | `80–100ms` | `ease-out` | All (1–10) |
| Hover state (button, card shadow, link) | `150–200ms` | `ease-out` | All (1–10) |
| Tooltip & dropdown menu open | `140–180ms` | `cubic-bezier(0.16, 1, 0.3, 1)` | All (1–10) |
| Modal / Dialog open (`0.95 -> 1` + fade) | `200–240ms` | `ease-out` | All (1–10) |
| Drawer / Mobile Bottom Sheet slide | `260–300ms` | `cubic-bezier(0.32, 0.72, 0, 1)` | All (1–10) |
| Onboarding step cross-fade / slide | `240–280ms` | `ease-out` | 3–10 |
| Marketing scroll reveal (`Y: 20px`) | `450–550ms` | `ease-out` | 3–10 (Marketing only) |
| Marketing route View Transition | `200–260ms` | `ease-out` | 4–10 (Marketing only) |
| App interior route transition | `0–100ms` | `ease-out` | Always Quiet (1–2) |
| Progress bar fill | `450–500ms` | `ease-out` | All (1–10) |
| Toast enter / exit | `200ms` in / `150ms` out | `ease-out` / `ease-in` | All (1–10) |

Always honor `prefers-reduced-motion` across CSS and JS:

```css
@media (prefers-reduced-motion: reduce) {
  *, *::before, *::after {
    animation-duration: 0.01ms !important;
    animation-iteration-count: 1 !important;
    transition-duration: 0.01ms !important;
    scroll-behavior: auto !important;
  }
}
```

In JS/React without Framer Motion:
```tsx
const prefersReducedMotion =
  typeof window !== "undefined" &&
  window.matchMedia("(prefers-reduced-motion: reduce)").matches
```

---

## Micro-Interaction Catalog

Use clean, GPU-composited utilities so everyday interactions feel responsive and solid:

- **Button press:** `active:scale-[0.98] transition-[background-color,transform] duration-100 ease-out`
- **Toggle switch thumb:** `transition-transform duration-200 ease-out data-[state=checked]:translate-x-5` paired with smooth track color shift (`transition-colors duration-200`).
- **Checkbox / save check:** Quick pop-in starting at `0.85` (never `0`) with `duration-150 ease-out`.
- **Tab indicator:** Smooth sliding underline or active pill (`transition-[transform,width] duration-200 ease-out`).
- **Dropdown / Popover open:** `origin-(--radix-popover-content-transform-origin) animate-in fade-in-0 zoom-in-95 duration-150 ease-out` (verify `tailwindcss-animate` or `tw-animate-css` is installed).
- **Copy-to-clipboard button:** Cross-fade `<Copy />` to `<Check className="text-emerald-600 dark:text-emerald-400" />` + inline `"Copied"` label for `2000ms` (never jump button width).
- **Favorite / bookmark toggle:** Subtle pulse to `scale-115` then settle to `scale-100` over `200ms ease-out` — never overshoot wildly.
- **Progress bar fill:** `transition-all duration-500 ease-out` on inner indicator width/scaleX.
- **Live counters & totals:** Format with `tabular-nums` so animated or updated counts never shift adjacent text horizontally.
- **Notification badge:** Enter cleanly (`animate-in zoom-in-75 fade-in-0 duration-200`), never bounce continuously in perpetuity.

---

## Page Transitions & Scroll Behavior

### Marketing Page Transitions (Dial 4–10)

- Wrap programmatic navigation with the browser's View Transitions API progressively:
  ```tsx
  if (typeof document !== "undefined" && "startViewTransition" in document && !prefersReducedMotion) {
    ;(document as Document & { startViewTransition: (cb: () => void) => void }).startViewTransition(() => {
      router.push(href)
    })
  } else {
    router.push(href)
  }
  ```
- Smooth anchor jumps with sticky-header clearance (`scroll-margin-top: 5rem;` in CSS, `scroll-behavior: smooth;` only when reduced-motion is off).
- Keep top route progress bars thin (`2–3px` height, `bg-primary`), never covering content with full-screen spinners between pages.

### Scroll Reveals (Dial 3–10, Marketing Only)

- Trigger only below the fold (`viewport={{ once: true, amount: 0.15 }}`), `20px` vertical travel max, `50–60ms` stagger capped at 6 steps.
- With CSS + `IntersectionObserver` (zero JS library bloat):
  ```css
  .reveal {
    opacity: 0;
    transform: translateY(20px);
    transition: opacity 0.45s ease-out, transform 0.45s ease-out;
  }
  .reveal.is-visible {
    opacity: 1;
    transform: translateY(0);
  }
  @media (prefers-reduced-motion: reduce) {
    .reveal { opacity: 1; transform: none; transition: none; }
  }
  ```

---

## Dark Mode Motion Considerations

- **No harsh glow animations in dark mode:** Strip shadow-glow pulses (`shadow-primary/40`) and bright specular border sweeps that look flashy or gaming-oriented on dark cards.
- **Theme-aware skeletons:** Always use `bg-muted animate-pulse` (never hardcoded `bg-gray-200`) with geometry matching the loaded component (`rounded-md` text bar, `rounded-xl` card).
- **Theme-aware loaders & progress bars:** Use `text-muted-foreground` or `text-primary` on `<Loader2 className="animate-spin" />` so indicators never disappear against dark surfaces.
- **Theme-aware confetti:** Read resolved CSS custom properties or pass both brand accent and high-contrast light/gold particles so confetti bursts clearly on either canvas.
- **Desaturated ambient gradients:** If Dial 6–10 uses a slow ambient gradient hero, reduce chroma/opacity in `.dark` (`opacity-15 dark:opacity-10`) so text contrast stays crisp.

---

## Loading & Milestone Celebrations

- **Shape-matched skeletons:** Never show one blank centered spinner when loading a grid of cards or a client table; match row heights and radii accurately.
- **Button loading state:** Disable immediately, preserve width, show `<Loader2 className="mr-2 h-4 w-4 animate-spin" />` + `"Saving..."` (skip spinners entirely on sub-300ms saves — show instant `"Saved"` inline).
- **Celebration (onboarding finished / payment confirmed):** Use a brief non-looping `canvas-confetti` burst (when `!prefersReducedMotion`) or crisp animated SVG checkmark (`400–500ms`) paired with a calm summary screen. Never replay on repeat page visits.

---

## Icon Policy

### Family & Sizing Contract

Default to **`lucide-react`** via direct named imports (tree-shakeable). For warmer consumer apps where outline strokes feel cold, consider **`@phosphor-icons/react`** (`fill` or `duotone` for feature illustrations/empty states, `regular` for UI controls) or **`@heroicons/react` solid**. Use **one icon family per surface** — never mix outline and solid styles side by side on the same toolbar.

Maintain strict size and stroke discipline:

| Context | Size | Stroke Width | Notes |
|---|---|---|---|
| **Inline text / badge / table row icon** | `16px` (`h-4 w-4`) | `2` | Align vertically with text (`shrink-0`) |
| **Buttons, inputs, sidebar nav, header chrome** | `20px` (`h-5 w-5`) | `1.5` or `1.75` | Optical padding: 2px tighter on icon side (`pl-3.5 pr-4`) |
| **Standalone icon action / mobile bottom tab** | `24px` (`h-6 w-6`) | `1.5` | Wrap in >= `44×44px` (`h-11 w-11`) hit target |
| **Feature spotlight / empty-state icon badge** | `24–32px` inside `48–56px` tile | `1.5` | Use distinct domain icons, never identical stars/sparkles |

### Brand Icons & Banned Icons

- **Brand logos (Stripe, Google, Apple, Slack):** Use `simple-icons` or official SVGs; never approximate logos with generic Lucide icons.
- **Banned AI clichés:** Never use ✨ (`Sparkles`), `Wand2`, or 🤖 (`Bot`) as shorthand for intelligent features — explain what the tool actually automates in plain language with a domain-specific icon (`CalendarCheck`, `FileText`, `Clock`).
- **Never mix Lucide icons and raw OS emojis** (`🚀`, `🔥`, `💡`) inline inside the same toolbar, nav list, or card header.

---

## Illustration Policy

Illustrations warm up empty states, onboarding steps, 404/error screens, and milestone pages where icons alone feel clinical.

- **One visual style per product:** Do not mix flat vector people, 3D clay renders, and sketchy doodles across different screens.
- **Adapt to brand tokens:** Use customizable vector systems — **Undraw** (`https://undraw.co`), **Storyset** (`https://storyset.com`), **Humaaans** (`https://humaaans.com`), or **Open Doodles** (`https://www.opendoodles.com`) — recolored to match your `--primary` and dark-mode background cleanly.
- **Inline SVG vs AI-generated art vs Lottie/Rive:**
  - *Inline SVG:* Ideal for crisp empty states, onboarding cards, and error graphics where CSS variables (`currentColor`, `var(--primary)`) automatically adapt to light and dark mode.
  - *AI-generated / raster editorial imagery:* Use only when an editorial art style is consistent across the whole site and exported as crisp WebP/AVIF at exact aspect ratios (never mix mismatched random prompts).
  - *Lottie / Rive:* Reserve strictly for high-value onboarding explanations or signature celebration screens — never install heavy Lottie runtimes for simple loading spinners or hover effects CSS handles in 4 lines.
- **Sizing & Accessibility:** Empty states `120–180px`; onboarding steps `200–260px`; full celebration screens up to `360px`. Use descriptive `alt` when the illustration teaches something unique, or `alt=""` when adjacent headings already state the message.

---

## Opt-In Sound Design (Optional)

A tiny handful of consumer and workspace products pair milestone completions (e.g., clearing an inbox, receiving a payment) with subtle audio cues. If implemented:

- Keep sound **muted or strictly opt-in** (or provide an instant one-click mute toggle in Settings), honoring OS preferences.
- Trigger only inside explicit user gesture callbacks via Web Audio API or tiny preloaded clips (< 15KB) — never auto-play sound on page load or hover.

---

## Performance-Aware Animation Checklist

- Animate strictly **`transform` and `opacity`** (GPU-composited; zero layout thrashing).
- Use `will-change: transform` sparingly during active transitions and never apply it statically across dozens of DOM nodes.
- Prefer pure CSS `@keyframes` and CSS transitions over JavaScript `requestAnimationFrame` loops for loaders, progress bars, and hovers.
- Verify animations on a throttled CPU (4× slowdown in Chrome DevTools) and mid-range mobile hardware before shipping.

---

## Acceptance Checklist

- [ ] Motion calibrated to the project's Motion Intensity dial (and app interiors strictly Quiet 1–2)
- [ ] Zero scroll reveals above the fold; zero layout-shifting `hover:scale-105` or `hover:-translate-y` on cards
- [ ] Popovers/dialogs start from `0.94–0.97` scale (never `0`), anchor `transform-origin` to trigger, and use `ease-out` under `300ms`
- [ ] `prefers-reduced-motion` static fallback respected everywhere (CSS + Framer Motion + video/marquee)
- [ ] Dark mode skeletons, spinners, gradients, and confetti tuned with semantic tokens and zero harsh glow
- [ ] Single consistent icon family, matched size/stroke contract, optical alignment, zero ✨/🤖/emoji mixing
- [ ] Purely `transform`/`opacity` animations verified smooth on mobile without jank
