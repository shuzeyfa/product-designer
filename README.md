# Product Designer Skill

A comprehensive, standalone design skill for building client-facing SaaS apps, consumer web products, marketing and landing pages, onboarding flows, pricing pages, auth surfaces, and dashboards for non-technical users.

This skill is **fully independent** — it does not depend on any other skill, external service, or private path. It works with any AI coding agent that supports the SKILL.md format.

## Install

```bash
npx skills add farming-labs/product-designer --skill product-designer
```

Codex-targeted install:

```bash
npx skills add farming-labs/product-designer --skill product-designer --agent codex --yes
```

For local testing:

```bash
mkdir -p ~/.codex/skills
cp -R product-designer ~/.codex/skills/product-designer
```

Restart your agent after installing so the skill is discovered.

---

## What Makes This Skill Different

Most AI coding agents produce generic "AI slop" — purple gradients, glassmorphism panels, sparkle icons, and copy that says "seamless, powerful, next-generation." There is a subtler failure mode: the **"tech vibe"** — developer-tool aesthetics applied to products meant for clinic managers, small business owners, and everyday customers.

This skill prevents both failure modes through:

1. **Configurable Design Dials** — Three dials (Design Variance, Motion Intensity, Visual Density) that adapt output to the specific product context, from conservative enterprise to bold brand showcase.
2. **Design Psychology Integration** — Hick's Law, Fitts's Law, Von Restorff Effect, and other cognitive principles woven directly into actionable rules.
3. **Comprehensive Dark Mode System** — Full semantic token architecture, theme switching, FOUC prevention, and contrast testing guidance.
4. **17 AI-Slop Detection Patterns** — An automated audit script that catches generic patterns and developer-tool tells before they ship.
5. **60-30-10 Color & OKLCH Tinted Neutrals** — Proportional color guidance and optical craft (concentric radii, `tabular-nums`, `text-balance`) that prevent generic output.
6. **Comprehensive State Design** — Every surface covers loading, empty, error, success, hover, focus, mobile, and dark mode states.

---

## What This Skill Guards Against

### AI-Generated Aesthetic Traps
- Purple/indigo gradients as the brand color
- Glassmorphism panels stacked on gradients
- Sparkle icons on every AI feature
- "Seamless, powerful, next-generation" copy
- Three floating metric cards with made-up numbers
- Generic stock photography
- Forms using placeholder text as labels
- Empty states that just say "No data found"
- Lazy `hover:scale-105` on every card
- Random floating gradient orbs
- Identical icons for every feature card

### Developer-Tool Tells ("Tech Vibe")
- `uppercase tracking-widest` eyebrows above every section
- `font-mono` used as chrome rather than for actual code
- Dark mode as the default canvas
- Command palette (⌘K) as primary navigation
- Version numbers or changelogs in the hero
- Terminal windows or code blocks as hero imagery
- Inter chosen by reflex rather than on purpose

Every reference file actively prevents these patterns and pushes toward specific, human, brand-grounded design decisions.

---

## Skills

- **`product-designer`**: Design and build polished client-facing web products for SaaS apps, consumer products, marketing sites, onboarding flows, pricing pages, auth surfaces, and dashboards for non-technical users. Covers human-centered visual language, design psychology, dark mode design, background image system, trust signals, 60-30-10 color theory, configurable design dials, warm motion and illustration guidance, form best practices, mobile-first interaction patterns, conversion optimization, and an AI-slop risk scanner.

---

## Bundled Resources

| File | Purpose |
|------|---------|
| `SKILL.md` | Entry point — workflow, design dials, quick start, and example requests |
| `references/design-language.md` | Visual language: color theory, 60-30-10 system, typography, radius, spacing, shadow, background images, dark mode design, semantic tokens, AI-trap anti-patterns, page archetypes, component style contract, performance considerations |
| `references/implementation-patterns.md` | Code patterns for hero sections, pricing tables, auth surfaces, onboarding flows, testimonials, dashboards, dark mode implementation, semantic token setup, footer, FAQ, CTA bands, and notification patterns |
| `references/interaction-language.md` | Interaction grammar: forms, CTAs, multi-step flows, loading/empty/error/success states, trust interactions, conversion optimization, UX writing, keyboard accessibility, mobile behavior, and dark mode interactions |
| `references/motion-and-icons.md` | Motion vocabulary calibrated to design dials, icon policy, micro-interaction catalog, illustration guidance, animation performance rules, and dark mode motion considerations |
| `scripts/product_audit.py` | Python scanner — detects background images, trust signals, auth/pricing/onboarding surfaces, dark mode readiness, 17 categories of AI-slop risk, design psychology compliance, performance hygiene, quick wins, and form label safety |

---

## Running the Audit Script

Before starting a design pass on a client project:

```bash
python /path/to/product-designer/scripts/product_audit.py <project-path>
```

Output includes:

- Detected stack, scripts, and top-level **Quick Wins**
- **AI-slop risk warnings** — 17 signals including sparkle icons, generic copy, generic hero clichés, purple/indigo as primary, glassmorphism, excessive radius, decorative orbs, lorem ipsum, placeholder CTAs, placeholder testimonial names, fake metrics, neon glow, lazy scale hover, uniform `transition-all`, decorative `animate-ping` live dots, developer-tool signals, and mono as chrome
- **Dark mode readiness** — detects theme tokens, `prefers-color-scheme` usage, dark class usage, theme toggle/provider, and potential hardcoded white/black contrast issues
- **Design psychology & craft** — CTA balance, trust signal proximity on pricing/auth screens, crowded navigation alerts (>7 links), long form alerts (>5 fields), and modern craft tokens (`tabular-nums`, `text-balance`, `text-pretty`, `overscroll-contain`)
- **Performance signals** — `next/image` vs raw `<img>`, `priority` / `loading="lazy"` markers, `next/font` vs external font CDN links
- **Form label risks** — files with `placeholder=` but no visible `<label>`
- Product signals and conversion surfaces
- Background image files, trust signal files, auth/pricing/onboarding files
- Radius usage with excessive-radius flags
- Common raw colors (flag for semantic token use)
- Files ranked by design attention needed

JSON output for programmatic use:

```bash
python /path/to/product-designer/scripts/product_audit.py <project-path> --json
```

---

## Example Requests

```text
Use $product-designer to make this landing page feel premium and trustworthy.
```

```text
Polish this onboarding flow so new users feel guided and confident.
```

```text
Redesign this pricing page so it is clear, scannable, and converts.
```

```text
Make this client dashboard feel clean and approachable for non-technical users.
```

```text
Add a full-bleed hero with a background image that still reads well on mobile.
```

```text
Improve the empty and error states so they feel encouraging, not broken.
```

```text
Build the auth page as a split-screen with a brand image and a focused sign-in form.
```

```text
Add dark mode to this SaaS app with proper semantic tokens and contrast.
```

```text
Use design variance 7 — make this brand landing page bold and distinctive.
```
