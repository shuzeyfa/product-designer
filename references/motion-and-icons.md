# Motion and Icons Reference

Use this reference before adding transitions, loaders, hover feedback, page reveals, celebration states, sound cues, icons, or illustrations to a client-facing or consumer web product.

---

## Motion Intensity Dial Integration (1–10)

Calibrate animation scope directly to the **Motion Intensity dial** chosen in `SKILL.md`:

- **Hero photograph (3 and up):** on load, `scale(1.06)` to `1` over `1.6s`, once, `cubic-bezier(0.16, 1, 0.3, 1)`. At 6 and up it may then drift between `1` and `1.04` over `20s`, with a pause control. Only the image moves: headline and button are visible from the first paint. This is the one exception to the 480ms limit.
- **1–2 · Quiet (CSS Transitions Only):** Hover color/shadow transitions (`150ms ease-out`), `:active` tactile press, `focus-visible` rings, `animate-pulse` skeletons, inline save checkmarks. No scroll reveals. No route entrance animations.
- **3–5 · Breathing (Default Client SaaS):** Quiet, plus marketing scroll reveals below the fold (`20px` Y, `480ms ease-out`, `once: true`, stagger `60ms`, at most 6 items), onboarding step cross-fades (`240ms`), and one milestone celebration.
- **6–10 · Cinematic (Brand Launch & Editorial Only):** Breathing, plus marketing view transitions (`240ms`), shared-element layout motion, and a slow ambient hero drift (`10s ease-in-out`). Parallax stays under a 20% speed delta.

**App interiors stay Quiet.** Dashboards, tables, drawers, forms, and settings use the Quiet row no matter how high the marketing dial is. Route changes inside the app are `100ms` or instant.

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
- **Page loader:** only when a route takes longer than about 300ms. One small mark in the brand color, never a timed splash screen. `loading.dev` is an optional source of spinners; use one style per product.
- **The 300ms responsiveness rule:** Micro-interactions, button feedback, dropdowns, and dialogs stay under `300ms` (`120–240ms`). Marketing scroll reveals are `480ms`. Completion celebrations are `480ms`. Nothing else runs longer.
- **Interruptible motion:** Never lock UI clicks until a closing or switching animation finishes. Transitions must reverse cleanly mid-flight if the user clicks again.
- **One intentional animation per viewport:** Never make cards, badges, headlines, and background gradients compete simultaneously.

---

## Motion Anti-Patterns — Never Ship

- **Scroll-triggered fade-ins above the fold.** The hero headline, subhead, CTA, and hero image must be immediately painted (`opacity: 1`) on load — zero entrance delay blocking LCP. The hero photograph may move with `transform`; it may not fade in.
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
| Marketing scroll reveal (`Y: 20px`) | `480ms` | `ease-out` | 3–10 (Marketing only) |
| Marketing route View Transition | `240ms` | `ease-out` | 6–10 (Marketing only) |
| App interior route transition | `0–100ms` | `ease-out` | Always Quiet (1–2) |
| Progress bar fill (`scaleX`) | `480ms` | `ease-out` | All (1–10) |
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

In React, read the media query after mount so the server and the first client render match:

```tsx
function usePrefersReducedMotion() {
  const [reduced, setReduced] = React.useState(false)
  React.useEffect(() => {
    const media = window.matchMedia("(prefers-reduced-motion: reduce)")
    const update = () => setReduced(media.matches)
    update()
    media.addEventListener("change", update)
    return () => media.removeEventListener("change", update)
  }, [])
  return reduced
}
```

---

## Micro-Interaction Catalog

Use clean, GPU-composited utilities so everyday interactions feel responsive and solid:

- **Button press:** `active:scale-[0.98] transition-[background-color,transform] duration-100 ease-out`
- **Toggle switch thumb:** `transition-transform duration-200 ease-out data-[state=checked]:translate-x-5` paired with smooth track color shift (`transition-colors duration-200`).
- **Checkbox / save check:** Quick pop-in starting at `0.85` (never `0`) with `duration-150 ease-out`.
- **Tab indicator:** Slide a fixed-width underline with `translateX` only (`transition-transform duration-200 ease-out`). Do not animate `width`.
- **Dropdown / Popover open:** `origin-[var(--radix-popover-content-transform-origin)] animate-in fade-in-0 zoom-in-95 duration-150 ease-out`. The arbitrary `origin-[var(...)]` class works in Tailwind v3 and v4. `origin-(--token)` is v4-only. Confirm `tailwindcss-animate` (v3) or `tw-animate-css` (v4) is installed before using `animate-in`.
- **Copy-to-clipboard button:** Cross-fade `<Copy />` to `<Check className="text-success" />` plus an inline `"Copied"` label for `2000ms`. Keep the button width stable.
- **Favorite / bookmark toggle:** Pulse to `scale-[1.15]`, then settle to `scale-100`, over `200ms ease-out`. `scale-115` is not a default Tailwind class.
- **Progress bar fill:** `origin-left transition-transform duration-[480ms] ease-out` driven via `style={{ transform: "scaleX(" + progress + ")" }}` (`progress` from `0` to `1`). Do not use `transition-all` or animate `width`.
- **Live counters & totals:** Format with `tabular-nums` so animated or updated counts never shift adjacent text horizontally.
- **Notification badge:** Enter cleanly (`animate-in zoom-in-75 fade-in-0 duration-200`), never bounce continuously in perpetuity.

---

## Page Transitions & Scroll Behavior

### Marketing Page Transitions (Dial 6–10)

- Use Next.js `<ViewTransition>` (with the App Router view-transition flag the current Next version documents). React commits the next screen inside that transition.
- Do not wrap `router.push()` in `document.startViewTransition()`. The router updates after the callback returns, so the transition often captures two identical frames.
- Smooth anchor jumps with sticky-header clearance (`scroll-margin-top: 5rem`). Set `scroll-behavior: smooth` only when reduced motion is off.
- Keep route progress bars thin (`2–3px`, `bg-primary`). Do not cover the page with a full-screen spinner between routes.

### Scroll Reveals (Dial 3–10, Marketing Only)

- Trigger only below the fold (`viewport={{ once: true, amount: 0.15 }}`), `20px` vertical travel max, `50–60ms` stagger capped at 6 steps.
- With CSS + `IntersectionObserver` (zero JS library bloat):
  ```css
  .reveal {
    opacity: 0;
    transform: translateY(20px);
    transition: opacity 480ms ease-out, transform 480ms ease-out;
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
- **Desaturated ambient gradients:** If Dial 6–10 uses a slow ambient gradient hero, reduce chroma/opacity in `.dark` (`opacity-20 dark:opacity-10`) so text contrast stays crisp.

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
