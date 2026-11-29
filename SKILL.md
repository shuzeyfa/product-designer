---
name: product-designer
description: "End-to-end product design system for client-facing SaaS apps, consumer web products, marketing sites, onboarding flows, pricing pages, dashboards for non-technical users, and client-delivered web applications. Use when the user asks to make UI/UX/design/frontend feel premium, warm, trustworthy, approachable, clean, or client-ready; when editing TSX/JSX/CSS/Tailwind/shadcn/Radix interfaces for non-developer audiences; or when adding background images, soft layouts, onboarding flows, pricing sections, hero sections, auth surfaces, or any surface where the end user is a client, customer, or non-technical person."
---

# Product Designer

## Overview

Use this skill to turn functional frontend work into a polished, human-centered product that clients trust and customers enjoy using. The goal is not technical credibility — it is clarity, warmth, and confidence. Read the product and its audience first, then improve the actual experience rather than decorating the surface.

This is a fully independent, standalone skill. It does not depend on any other skill, external service, or private path.

## Quick Start

1. Inspect the project before proposing any visual direction:

```bash
python /path/to/product-designer/scripts/product_audit.py <app-or-package-path>
```

2. Read `references/design-language.md` before touching color, typography, layout, background images, spacing, dark mode, or component style.
3. Read `references/implementation-patterns.md` when building reusable sections, landing pages, auth surfaces, pricing tables, onboarding flows, or dashboard layouts for non-technical users.
4. Read `references/interaction-language.md` before changing forms, onboarding steps, CTAs, navigation, error states, success feedback, or any flow a non-technical user will walk through.
5. Read `references/motion-and-icons.md` before adding transitions, page animations, hover effects, loaders, or choosing an icon style.
6. Implement the smallest complete design pass that meaningfully improves the real user experience.
7. Run the app's typecheck/build/tests when available, then verify the edited screens in a browser across desktop and mobile — paying particular attention to how a non-technical user would perceive the result.

---

## Design Dials — Adapt to the Project Brief

Before writing a single line of code, evaluate the project brief and set three configuration dials. These dials adapt the skill's opinionated defaults to the specific product context. Each dial ranges from 1 (minimum) to 10 (maximum).

### 1. Design Variance (default: 4)

How unique or experimental the layout is compared to standard SaaS templates.

- **1-3 (Conservative)**: Clean, familiar patterns. Standard hero + features + pricing + CTA structure. Best for enterprise, healthcare, financial, and government clients who value predictability.
- **4-6 (Balanced)**: Thoughtful departures from templates — asymmetric layouts, editorial rhythm, one or two unexpected visual moments. Best for most SaaS products and consumer apps.
- **7-10 (Distinctive)**: Bold, art-directed layouts. Dramatic whitespace, unconventional grid, strong brand personality. Best for creative tools, lifestyle brands, and products competing in crowded markets where standing out matters.

### 2. Motion Intensity (default: 3)

How much animation and transition the product uses.

- **1-2 (Quiet)**: CSS transitions only. Hover states, focus rings, loading spinners. No scroll reveals, no entrance animations. Best for dashboards, tools, and apps where users return daily and speed is the priority.
- **3-5 (Breathing)**: Subtle scroll reveals on marketing pages (20px Y, 500ms), calm loading skeletons, smooth page transitions, celebration on key milestones. Best for most SaaS products.
- **6-10 (Cinematic)**: Orchestrated scroll animations, shared layout transitions, parallax, animated backgrounds. Best for brand showcase sites, launch pages, and portfolio products. Never for app interiors.

### 3. Visual Density (default: 5)

How much whitespace vs. information packing the design uses.

- **1-3 (Spacious)**: Generous padding, large type, single focus per viewport. Best for marketing sites, landing pages, and products targeting non-technical users who need to feel calm and guided.
- **4-6 (Balanced)**: Standard SaaS density. Enough whitespace to breathe, enough content to feel productive. Best for most client-facing dashboards and apps.
- **7-10 (Dense)**: Compact spacing, smaller type, more content per viewport. Best for power-user dashboards, analytics tools, and admin panels — but avoid this for first-time or non-technical users.

State your chosen dial values in a brief comment before the design pass. If the user does not specify a vibe, use the defaults (4, 3, 5).

**Brief keyword dial overrides:** If the brief mentions *regulated, medical, healthcare, clinic, banking, finance, insurance, legal,* or *enterprise trust*, pin Design Variance to `2-3` and Motion Intensity to `1-2`. Regardless of marketing page dials, **app interiors (dashboards, settings, forms, tables) always operate at Quiet Motion (`1-2`)**.

---

## Workflow

### 1. Understand the Audience and Surface

Before touching a single class, answer these questions:

- Who is the primary user? A client, a customer, a non-technical employee, a buyer?
- What is the job of this screen? Sell, onboard, retain, inform, collect, or reassure?
- What emotion should the user feel? Trust, confidence, delight, calm, curiosity, urgency?
- Is this a marketing surface, a product surface, or a hybrid?
- What does the user see first, and does it immediately answer "what is this, and why should I care?"

Identify the surface type before choosing any visual direction:

- **Marketing / landing page**: sell the product, establish trust, guide to CTA
- **Onboarding flow**: reduce anxiety, celebrate progress, make the first step obvious
- **Client-facing SaaS dashboard**: useful immediately, non-intimidating, data with context
- **Pricing page**: clear value, easy comparison, confident CTA, trust signals
- **Auth surface**: minimal friction, clear error recovery, brand moment
- **Settings / profile**: predictable, calm, no surprises
- **Empty / first-use states**: encouraging, never cold or broken-feeling

### 2. Set a Human-Centered Design Direction

Choose the visual direction from the user's job, not from trends. Apply the following design psychology principles as intuitive guardrails:

**Cognitive load management (Hick's Law):** Reduce the number of choices per viewport. One primary CTA. Progressive disclosure for complex features. Break long forms into steps. The user should never stare at a screen and wonder "what am I supposed to do here?"

**Target accessibility (Fitts's Law):** Make the most important action the largest, highest-contrast element, positioned where the user's attention naturally lands. On mobile, place primary actions in the thumb zone (bottom center). Never make a critical CTA small, low-contrast, or far from the content that motivates it.

**Distinctiveness (Von Restorff Effect):** The recommended pricing tier, the primary CTA, and the most important metric should visually break from the pattern of their siblings. One contrasting element among similar ones is remembered. When everything is highlighted, nothing is.

**Trust through specificity (Social Proof):** Real names, real photos, real numbers with context, and real logos build trust. Generic placeholders ("10,000+ users", "Sarah M., Founder") destroy it. Place trust signals adjacent to friction points — near CTAs, payment steps, and sign-up forms — not only at the bottom of the page.

**Progressive disclosure (Miller's Law):** Humans hold 5–9 items in working memory. Group information into chunks. Format phone numbers, card numbers, and long IDs in segments. Never show all features, all settings, or all options at once.

Then define the visual grammar in tokens before writing components:

- Background: white, near-white, warm OKLCH tinted neutral, or a full-bleed image with overlay. Light by default — dark-first is a developer-tool convention. When dark mode is needed, use deep tinted charcoal (never pure `#000000`), stepped surface elevation, and desaturated accents — see "Dark Mode Design" in `references/design-language.md`.
- Surface: card white, soft gray, or translucent panel over image
- Text: near-black primary, medium-gray secondary, muted hint text — apply `text-balance` on headings, `text-pretty` on body copy, and `tabular-nums` on all prices, metrics, timers, and table numbers
- Brand accent: one primary color for CTAs, links, and selected states. Follow the **60-30-10 rule**: 60% neutral canvas, 30% supporting structure, 10% brand accent.
- Radius: soft by default — `rounded-lg` for controls and inputs, `rounded-xl` for cards and panels, `rounded-2xl` for image containers, `rounded-full` for pills and avatars only. Keep nested rounded containers optically parallel with **concentric radius math** (`Outer Radius = Inner Radius + Padding`).
- Spacing: generous — sections breathe, cards have room, type has line-height. Use an 8px base grid and apply **optical alignment** on icon-button padding and irregular icons.
- Shadow: soft and layered in light mode; border-first stepped elevation in dark mode
- Motion: smooth, purposeful, never distracting — `ease-out` under 300ms for UI controls, starting popovers/dialogs from `scale(0.94–0.97)` (never `scale(0)`), calibrated to the Motion Intensity dial.

### 3. Use Background Images and Visual Texture With Intention

Background images are a first-class tool in this skill when they serve the product story:

- Use full-bleed background images in hero sections when the product, lifestyle, or brand has a strong visual identity.
- Always pair image backgrounds with a gradient or color overlay that keeps text readable. Never place text directly on a busy image without protection.
- Prefer images that feel authentic, not stocky: real product screenshots, real environments, editorial photography.
- For SaaS and client apps, abstract or gradient backgrounds work well when they establish brand tone without distracting from the UI.
- Use subtle texture, grain, or noise overlays to add warmth to flat color backgrounds — keep them barely visible, not decorative wallpaper.
- Background sections should feel intentional: use them for heroes, feature callouts, pricing bands, or CTA sections — not randomly throughout the page.
- Always test image backgrounds at mobile widths; reposition, darken, or replace them when text becomes unreadable on small screens.
- Respect `prefers-reduced-motion` for any animated or parallax background behavior.

### 4. Design the Whole State, Not Just the Happy Path

Cover expected states before calling the UI done:

- Loading and skeleton states that feel calm, not broken
- Empty states with a friendly message and a clear next action — never a blank white box
- Error states that explain what happened in plain language and offer recovery
- Success and confirmation states that celebrate the user's action
- Hover, focus-visible, pressed, and disabled states that feel polished
- Mobile layouts that reflow rather than shrink — primary actions always reachable
- Long content, overflow text, narrow viewports, and touch targets (minimum 44x44px)
- Light and dark mode states — both must look intentional, not auto-inverted

### 5. Apply Product Craft Rules

- Make the primary action obvious. There should be one dominant CTA per viewport (Hick's Law), kept on a single line (`whitespace-nowrap`) with consistent Verb + Noun wording (never conflicting `"Get started"` / `"Try free"` / `"Sign up"` duplicates for the same action).
- Keep the above-the-fold hero disciplined: headline <= 2 lines, subhead < 20 words, primary CTA, and real product proof all visible without scrolling.
- Use real copy. Avoid lorem ipsum, banned filler words (`"seamless"`, `"elevate"`, `"next-generation"`), and cliché placeholder names (`"Jane Doe"`, `"John Smith"`). Write as if speaking directly to the user.
- Keep forms short. Ask only what is needed. Group related fields. Mark optional fields as "(optional)" rather than marking required fields with asterisks.
- Trust signals matter: logos, testimonials, review counts, security badges, and money-back guarantees belong near friction points (Von Restorff + Social Proof).
- Use images and illustrations purposefully — they should explain or reassure, not decorate.
- Soft radius is the default. `rounded-lg` for controls, `rounded-xl` for cards, `rounded-2xl` for image containers, `rounded-full` for pills and avatars only. Keep nested padding + inner radius concentric.
- Generous whitespace reads as premium. Tight spacing reads as cheap (Aesthetic-Usability Effect).
- One brand color does more than five. Keep the accent palette constrained (60-30-10).
- Avoid hero sections that only show marketing text. Show the actual product, a screenshot, a preview, or a result.
- Keep navigation simple (4–6 marketing items, 5–7 sidebar routes). Clients and consumers do not read nav bars — they scan for one familiar label.
- Do not import developer-tool vocabulary. No `uppercase tracking-widest` eyebrow above every section, no `font-mono` chrome, no command palette as primary navigation, no version badges or pulsing `LIVE` dots in the hero. These are the tells that make a client app feel like a dev tool. See "Developer-Tool Tells" in `references/design-language.md`.

### 6. Verify Like a Product Designer

Before finishing:

- Run formatter/linter/typecheck/build/test commands that are standard in the repo.
- Start the dev server and walk through the flow as if you were the client seeing it for the first time.
- Check desktop and mobile widths for broken layouts, clipped text, unreadable contrast over backgrounds, lost CTAs, and broken form states.
- If dark mode exists, verify that all text passes WCAG AA contrast, borders are visible, and brand colors are appropriately desaturated.
- Ask: does this feel trustworthy? Does it feel finished? Would a non-technical client be proud to show this to their users?
- Summarize changed files and the verification performed.

---

## Bundled Resources

- `scripts/product_audit.py`: project scanner for stack detection, UI file analysis, background/image usage, radius scale, color tokens, dark mode readiness, 17 categories of AI-slop risk, design psychology compliance signals, performance signals, quick wins, and form label safety.
- `references/design-language.md`: comprehensive visual language for SaaS apps, consumer products, and client-delivered web applications — covering color theory, typography, radius, spacing, shadow, background images, dark mode design, AI-trap anti-patterns, developer-tool tells, page archetypes, and the 60-30-10 color system.
- `references/implementation-patterns.md`: component and section patterns for building polished client-facing products — heroes, pricing tables, auth surfaces, onboarding flows, testimonials, dashboards, dark mode implementation, and semantic token architecture.
- `references/interaction-language.md`: interaction grammar for non-technical users — forms, onboarding, navigation, feedback, trust flows, mobile behavior, conversion optimization, and accessibility.
- `references/motion-and-icons.md`: motion vocabulary, icon choices, illustration policy, and animation rules calibrated to the Motion Intensity dial.

---

## Example Requests

- "Use `$product-designer` to make this landing page feel premium and trustworthy."
- "Polish this onboarding flow so new users feel guided and confident."
- "Redesign this pricing page so it is clear, scannable, and converts."
- "Make this client dashboard feel clean and approachable for non-technical users."
- "Add a full-bleed hero with a background image that still reads well on mobile."
- "Improve the empty and error states so they feel encouraging, not broken."
- "Build the auth page as a split-screen with a brand image and a focused sign-in form."
- "Add dark mode to this SaaS app with proper semantic tokens and contrast."
- "Use design variance 7 — make this brand landing page bold and distinctive."
