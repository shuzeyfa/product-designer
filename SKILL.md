---
name: product-designer
description: "End-to-end product design system for client-facing SaaS apps, consumer web products, marketing sites, onboarding flows, pricing pages, dashboards for non-technical users, and client-delivered web applications. Use when the user asks to make UI/UX/design/frontend feel premium, warm, trustworthy, approachable, clean, cinematic, or client-ready; when editing TSX/JSX/CSS/Tailwind/shadcn/Radix interfaces for non-developer audiences; or when adding a photographic hero, motion, soft layouts, onboarding flows, pricing sections, auth surfaces, or any surface where the end user is a client, customer, or non-technical person. Marketing and first-impression screens default to a large photograph, a short headline, one action, and image motion."
---

# Product Designer

## Overview

Use this skill to turn functional frontend work into a polished, human-centered product that clients trust and customers enjoy using. The goal is clarity, warmth, and confidence. Read the product and its audience first, then improve the actual experience rather than decorating the surface.

This skill is standalone. It does not depend on any other skill, external service, or private path.

Each rule has one home. Follow the home file when you implement. Do not invent a second version of a dial, a type scale, a motion duration, or a CTA rule.

| Decision | Home |
|---|---|
| Design dials, the art-direction gate, when to stop for photos | This file |
| Hue, type pair, image role, color, radius, spacing, shadow, dark surfaces, anti-patterns | `references/design-language.md` |
| Behavior, copy, forms, marketing-vs-app choice limits | `references/interaction-language.md` |
| Motion durations, icons, illustration | `references/motion-and-icons.md` |
| Pasteable section code | `references/implementation-patterns.md` |

## Quick Start

1. Inspect the project before proposing a visual direction:

```bash
python3 /path/to/product-designer/scripts/product_audit.py <app-or-package-path>
```

Treat the report as a hint list. `components/ui` primitives are skipped on purpose. A hit is a place to look, not an automatic rewrite.

2. Set the three dials and the four art-direction lines below. Say them in the work summary before editing.
3. Read only the reference that matches the change. Read a second file when the change crosses into that file's decision.
4. Implement the smallest complete pass that improves the real user's experience.
5. Run the repo's typecheck, build, or tests when they exist. Then verify the edited screens in a browser at desktop and mobile widths, including empty, error, and loading states.

## Design Dials

Before writing classes, set three dials from 1 to 10. Defaults are Variance 4, Motion 4, Density 5. State those values in the work summary.

**Brief keyword overrides:** If the brief mentions regulated, medical, healthcare, clinic, banking, finance, insurance, legal, or enterprise trust, pin Design Variance to 2–3 and Motion Intensity to 3 on marketing and first-run screens (one slow settle on the hero photograph, nothing else). App interiors (dashboards, settings, forms, tables, drawers) always use Quiet Motion 1–2 and Variance 1–4, including when the marketing site is louder.

Domain postures (which dials fit healthcare, finance, marketplaces, launches) live in `references/design-language.md`.

### 1. Design Variance (default: 4)

How far the layout departs from a familiar product page.

- **1–3 Conservative.** One column or a simple 12-column split. Equal cards. Standard header, hero, proof, pricing, FAQ, close. Best for healthcare, finance, legal, and government.
- **4–6 Balanced.** One asymmetric split and alternating photo or product sections. One featured pricing tier. Best for most client SaaS and consumer products.
- **7–10 Distinctive.** Editorial type contrast, full-bleed art, asymmetric margins. Best for brand launches and lifestyle marketing. Do not use this variance on app chrome.

### 2. Motion Intensity (default: 4)

Durations, easing, and what may move live in `references/motion-and-icons.md`. Use that table as written.

- **1–2 Quiet.** Hover, focus, press, and skeletons only. The hero photograph stays still.
- **3–5 Breathing.** Quiet, plus the hero photograph settling from `scale(1.06)` to `1`, below-the-fold marketing reveals, and one completion moment.
- **6–10 Cinematic.** Breathing, plus a slow drift on the hero photograph and marketing view transitions. Never on app interiors.

### 3. Visual Density (default: 5)

Apply this map. Do not invent a second spacing scale.

| Density | Sections | Cards | Body | Use |
|---|---|---|---|---|
| 1–3 Spacious | `py-20 md:py-28 lg:py-36` | `p-8` to `p-10` | `text-base` or `text-lg`, one idea per viewport | Marketing, first-run, anxious tasks |
| 4–6 Balanced | `py-16 md:py-24` | `p-6` to `p-8` | `text-base` | Default client apps and dashboards |
| 7–10 Dense | `py-10 md:py-14` | `p-4` to `p-5` | `text-sm`, filters and tables start high | Internal tools for trained operators |

Non-technical daily screens stay at density 4–6 even when the marketing page is spacious. First-run and marketing can be 1–3.

## Art Direction

Write these four lines in the work summary before any class. Then implement them. Hue, type, and image-role choices live in `references/design-language.md`. Do not reuse the previous product's palette or type pair. Do not leave the example hues (`162` / `75`) in the token sheet unless this product is actually that green.

1. **Subject.** One sentence: who it is for, and the place, object, or person it is about.
2. **Palette.** `--brand-hue` and `--neutral-hue`, and why.
3. **Type.** One display family and one body family, and why. Plus Jakarta Sans + DM Sans is not the default.
4. **Image role.** `photo`, `product`, or `type`.

`photo` is the default for marketing pages, launch pages, and the first screen a new person sees. The hero is a large photograph, a short headline, one action, and image motion. `product` is for a first screen whose job is to show this product's real UI. `type` is for a page about words (docs, a letter, a manifesto) and for an explicit request to use no photographs.

Do not stop to ask for images. Get one from the client, the repo, a free-license library, or an image generator, save it into the repo, and record where it came from. Sourcing, crop, and credit rules live in `references/design-language.md`. Never hotlink, and never ship a placeholder service.

Dashboards, settings, forms, tables, and drawers stay quiet and light. An empty state uses a small icon tile.

## Workflow

### 1. Understand the audience and surface

Before touching a class, answer:

- Who is the primary user? A client, a customer, a non-technical employee, a buyer?
- What is the job of this screen? Sell, onboard, retain, inform, collect, or reassure?
- What should they feel? Trust, confidence, delight, calm, curiosity?
- Is this a marketing surface, a product surface, or a hybrid?
- What do they see first, and does it answer "what is this, and why should I care?"

Surface types: marketing or landing page, onboarding, client dashboard, pricing, auth, settings, empty or first-use.

### 2. Set the direction from the audience

Apply the art-direction lines above, then `references/design-language.md` for color, type, radius, spacing, shadow, and dark surfaces. Apply `references/interaction-language.md` for choice limits. Marketing pages use the strict limits. App screens keep every action the job needs, grouped so the next step is obvious.

### 3. Open with a photograph

The image-led composition lives in `references/design-language.md`. A missing file is not a reason to ship a type-only hero. Source one photograph of this subject, keep the type short, and let the image move. Keep text on the photograph readable. Use the type-led opening only for image role `type`.

### 4. Design every state

Cover loading skeletons, empty states with a next step, plain-language errors, success next to the action, hover and focus-visible, disabled, and mobile. When the product has dark mode, check both themes. State patterns live in `references/interaction-language.md`.

### 5. Apply the craft homes

- CTA wording, form labels, and nav scope: `references/interaction-language.md`.
- Radius, type, color, and the tech-vibe ban: `references/design-language.md`.
- What is allowed to move: `references/motion-and-icons.md`.
- The hero is a photograph with a short headline and one action, unless the image role is `type` or `product`.

### 6. Verify like a product designer

- Run the formatter, linter, typecheck, build, or test command the repo already uses.
- Screenshot the running page and look at the images: `python3 /path/to/product-designer/scripts/screenshot.py <url>`. Fix what is wrong, then shoot once more. A code scan cannot tell whether a first screen looks good.
- Run the first-impression check in `references/design-language.md`.
- Walk the flow as the client seeing it for the first time, at a desktop width and at 320px.
- Check contrast on images, clipped text, lost CTAs, and broken form states.
- When dark mode exists, check text, borders, and focus rings in both themes.
- Summarize the files you changed and what you verified.

## Bundled Resources

- `scripts/product_audit.py` scans stack, images, radius, raw colors, dark-mode readiness, AI-slop hints, form-label hints, and performance hints. It skips `components/ui` and `components/primitives`.
- `scripts/screenshot.py` saves desktop and mobile screenshots and reports sideways scroll and broken images. It needs Python Playwright.
- `references/design-language.md` is the visual system.
- `references/implementation-patterns.md` is pasteable structure. Replace every `{placeholder}` with this product's real facts.
- `references/interaction-language.md` is behavior, copy, and the marketing-vs-app scope.
- `references/motion-and-icons.md` is motion, icons, and illustration.

## Example Requests

- "Use `$product-designer` to make this landing page feel premium and trustworthy."
- "Polish this onboarding flow so new users feel guided and confident."
- "Redesign this pricing page so it is clear, scannable, and converts."
- "Make this client dashboard feel clean and approachable for non-technical users."
- "Build the marketing hero as a full-bleed photograph, one short line, and one action, with the image settling in."
- "The docs page is about the words. Keep it type-led."
- "Improve the empty and error states so they feel encouraging, not broken."
- "Build the auth page as a calm centered form on the tinted canvas."
- "Add dark mode to this SaaS app with proper semantic tokens and contrast."
- "Use design variance 7 — make this brand landing page bold and distinctive."
- "Build a marketing page for a neighborhood bakery. There are no photos. Keep it minimal and finished."
