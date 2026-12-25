# Product Designer Skill

A standalone design skill for building client-facing SaaS apps, consumer web products, marketing and landing pages, onboarding flows, pricing pages, auth surfaces, and dashboards for non-technical users.

This skill is **fully independent** — it does not depend on any other skill, external service, or private path. Each rule lives in one file so nothing drifts or contradicts itself.

## Install

```bash
npx skills add shuzeyfa/product-designer --skill product-designer
```

Codex-targeted install:

```bash
npx skills add shuzeyfa/product-designer --skill product-designer --agent codex --yes
```

Local installation (Codex, macOS / Linux):

```bash
mkdir -p ~/.codex/skills
cp -R product-designer ~/.codex/skills/product-designer
```

Local installation (Claude Code):

```bash
mkdir -p ~/.claude/skills
cp -R product-designer ~/.claude/skills/product-designer
```

Local installation (Windows PowerShell):

```powershell
New-Item -ItemType Directory -Force -Path "$HOME\.codex\skills"
Copy-Item -Recurse -Force product-designer "$HOME\.codex\skills\product-designer"
```

Restart your agent after installing so the skill is discovered.

---

## Why This Skill Exists

Left unguided, AI coding agents fall into two failure modes on client-facing work:

1. **Generic AI Slop:** Purple-by-default gradients, glassmorphism stacked over blurs, sparkle icons (`✨`) on automation, fake placeholder metrics, and vague copy like *"seamless, next-generation solution."*
2. **The "Tech Vibe":** Developer-tool tropes (`uppercase tracking-widest` eyebrows everywhere, `font-mono` chrome, dark-first canvases, `⌘K` command palettes as main navigation, version tags in the hero) applied to products built for clinic managers, business owners, and everyday consumers.

`SKILL.md` prevents both with configurable **Design Dials** (Variance, Motion, Density), a per-product art direction (subject, brand and neutral hue, type pair, and image role) chosen before any classes, light-first OKLCH token roles with accessible dark mode parity, marketing-vs-app choice limits, and an automated audit scanner. Marketing and first-run screens open with a large photograph, very little type, one action, and image motion. Photos come from the client, free-license libraries, or generation, and are saved into the repo with their source recorded. Dashboards, settings, and forms stay quiet and light.

---

## Bundled Resources (Single Source of Truth)

| File | Responsibility |
|---|---|
| `SKILL.md` | Entry point — Design Dials, density spacing map, workflow, and rule routing |
| `references/design-language.md` | Visual system — domain postures, color/OKLCH rules, typography, radius/concentric math, dark surfaces, and anti-patterns |
| `references/implementation-patterns.md` | Pasteable Next.js + Tailwind (v3/v4 compatible) + shadcn/ui section patterns and OKLCH theme sheet |
| `references/interaction-language.md` | Behavior & copy — marketing-vs-app choice limits, CTA labels, forms, states, accessibility, and touch targets |
| `references/motion-and-icons.md` | Motion durations & easing, `prefers-reduced-motion`, icon sizing contract, and illustration policy |
| `scripts/screenshot.py` | Desktop and mobile screenshots, sideways-scroll and broken-image checks (needs Python Playwright) |
| `scripts/product_audit.py` | Python audit scanner (skips `components/ui` and `components/primitives`) |

---

## Running the Audit Script

Before starting a design pass on a client project:

```bash
python3 /path/to/product-designer/scripts/product_audit.py <project-path>
```

The scanner skips `components/ui` and `components/primitives`, strips `<pre>`/`<code>` blocks before checking AI-slop patterns (including `font-mono` chrome), and treats every finding as a place to inspect rather than a blind rewrite:

- **Quick Wins (Top 3):** Ranked actionable suggestions tailored to user-facing impact
- **AI-Slop & Tech-Vibe Signals (18 patterns):** Sparkle/wand icons, generic buzzwords, hero clichés, purple-as-default, glassmorphism, oversized card radii, decorative orbs, lorem ipsum, placeholder `"Submit"`/`"Click here"` CTAs, invented testimonial names, vanity round metrics, neon glows, `hover:scale-105` card lifts, `transition-all`, decorative `LIVE` pings, all-caps tracked eyebrows / `⌘K`, `font-mono` UI chrome, and stock or placeholder photo URLs
- **Dark Mode Readiness:** Theme CSS tokens, `.dark` / `dark:`, `color-scheme` / `prefers-color-scheme`, theme provider/toggle, and hardcoded white/black contrast risks
- **Design Psychology & Craft:** CTA balance, header nav crowding (`>8` links, ignoring `<footer>`), long non-settings/non-onboarding forms (`>12` fields), trust proximity on pricing/auth screens, and modern craft utilities (`tabular-nums`, `text-balance`, `text-pretty`, `overscroll-contain`, `scroll-mt-*`)
- **Performance Signals:** `next/image` vs raw `<img>`, `<Image priority>` / lazy loading markers, `next/font` vs external font CDN links
- **Form Label Risks:** TSX/JSX screens with inputs missing visible labels

JSON output for programmatic use:

```bash
python3 /path/to/product-designer/scripts/product_audit.py <project-path> --json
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
Build the landing page with a beautiful full-screen photo, a few words, and a gentle animation.
```

```text
Improve the empty and error states so they feel encouraging, not broken.
```

```text
Build the auth page as a calm centered form on the canvas with one narrow column.
```

```text
Add dark mode to this SaaS app with proper semantic tokens and contrast.
```

```text
Use design variance 7 — make this brand landing page bold and distinctive.
```

---

## License

MIT — see [LICENSE](LICENSE).
