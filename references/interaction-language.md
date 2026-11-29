# Interaction Language

Use this reference before changing how a client-facing or consumer-facing UI behaves. Every interaction should feel clear, safe, and unmistakably human — so a non-technical user never feels lost, judged, or tricked, and always knows what will happen before clicking.

---

## Core Interaction Principles

- **The next action must always be obvious (Hick's Law).** Decision time climbs with choice count. Present one dominant primary action per viewport; demote secondary paths visually.
- **Make critical targets effortless to hit (Fitts's Law).** Primary CTAs should be large, high-contrast, and anchored where reading finishes or where mobile thumbs naturally rest.
- **Tell the user what will happen before they click.** Name both action and outcome (`"Start 14-day free trial"` beats `"Submit"` or `"Get started"`).
- **Never blame the user.** Errors, empty screens, and waiting states must read like a calm assistant guiding next steps — never system jargon.
- **Confirm before anything irreversible.** Deleting records, canceling plans, or revoking access must require a calm, explicit second step.
- **Confirm right beside the action.** Inline `"Changes saved"` feedback next to a Save button reassures far better than a silent change or distant corner banner.
- **Keep layouts stable during loading (CLS = 0).** Reserve button width during spinners and preserve navigation shell geometry while data fetches.
- **Mobile is a primary surface, not a shrunk desktop.** One-column forms, thumb-reachable navigation, and bottom drawers replace squished desktop dialogs.
- **Polished interfaces feel easier to use (Aesthetic-Usability Effect).** Consistent hover, focus, and alignment details quietly earn trust when users try something unfamiliar.

---

## Navigation

Navigation communicates **where I am** and **where I can go** without forcing non-technical users to decode technical labels.

### Marketing Navigation

- **Keep links to 4–6 nouns (Miller's Law):** `"Features"`, `"Pricing"`, `"Customers"`, `"About"`, `"Sign in"`, plus one primary CTA button. Never cram 10+ top-level links into a bar.
- **Desktop visibility:** Never hide `"Sign in"` and the primary CTA inside a hamburger menu on desktop viewports.
- **Active route marker:** Combine color with font weight, underline, or subtle pill background so color-vision-deficient users still see where they are.
- **Sticky scroll behavior:** Anchor the marketing header cleanly (`sticky top-0 z-40`), tightening vertical padding gently on scroll (`py-3` vs `py-5`) so the primary CTA remains reachable without blocking content.
- **Mobile drawer:** Simple stacked list (not multi-level mega-menus), with the primary CTA anchored prominently near the top or bottom thumb zone.

### App Navigation (Client Workspace Shell)

- **Left sidebar (5–7 items max):** Use plain everyday words clients themselves speak (`"Appointments"`, `"Clients"`, `"Invoices"`, `"Team"` — never `"Entities"`, `"Orchestrator"`, `"Telemetry"`).
- **Separate secondary utilities:** Place `"Billing"`, `"Settings"`, `"Help & Support"`, and the user profile menu at the bottom of the sidebar.
- **Mobile bottom tab bar:** Anchor the 4–5 highest-frequency workflows along the bottom edge with safe-area padding (`pb-[env(safe-area-inset-bottom)]`), keeping secondary items in a clean drawer. Never bury core daily routes inside a top-left hamburger icon.
- **Breadcrumbs & URL state:** Render compact muted breadcrumbs (`text-xs text-muted-foreground`) for nested pages, and sync active tabs, search queries, and filters into URL parameters (`?status=unpaid&page=2`) so users can bookmark, refresh, or share links seamlessly.
- **Persistent help access:** Keep a visible `"Help"` link or support trigger inside the sidebar or top header so anxious users never feel stranded.

---

## Conversion Optimization Patterns

Design landing pages and product upgrade paths to remove friction at the exact moment a user evaluates trust:

- **1:1 attention ratio on campaign landing pages:** Strip extraneous navigation links and competing outbound paths when sending paid traffic or campaign visitors to convert.
- **Above-the-fold 3-second test:** Before scrolling, a cold visitor must immediately see: (1) what this product does, (2) who it is built for, (3) what outcome they get next, and (4) one clickable primary CTA.
- **F-Pattern and Z-Pattern anchoring:** Users scan horizontally across the top, drop down the left edge, and scan across key headings. Place value propositions top-left or crisp center; never bury core copy in the bottom-right corner.
- **Consistent CTA intent (no duplicate conflicting labels):** Never label three signup buttons `"Get started"`, `"Try free"`, and `"Create account"` on the same page. Pick one clear label (`"Start your 14-day free trial"`) and repeat it consistently.
- **Sticky conversion CTA on long pages:** On long marketing or pricing scrolls, reveal a compact sticky CTA bar or keep the header CTA pinned so the user never scrolls back up to act.
- **Proximity trust signals:** Never isolate logos, testimonials, review ratings (`4.9 / 5 from 340 clinics`), or security reassurance only in the footer. Place lightweight proof directly beneath hero CTAs, beside pricing columns, and next to card-entry fields.
- **Contextual soft paywalls:** Rather than hiding free-tier limits behind opaque error popups, show a helpful upgrade preview at the moment a user naturally clicks an advanced capability — explaining exactly what upgrading unlocks.
- **Loss aversion without fake scarcity:** Calmly highlight the risk of inaction (*"Stop losing 5+ hours a week chasing manual reminders"* or *"Your trial data stays saved until Friday"*). Never fake countdown timers or bogus `"Only 2 spots left"` banners.

---

## CTAs, Hierarchy & UX Writing

### CTA Hierarchy (Von Restorff Isolation)

- **One solid primary CTA per viewport:** Full brand accent saturation, largest hit area (`h-11` to `h-14`), and guaranteed **single-line label** (`whitespace-nowrap` with concise phrasing so text never wraps onto 2–3 lines).
- **Quiet secondary actions:** Style alternatives with `variant="outline"` or `variant="ghost"` so two equally heavy buttons never paralyze the decision.
- **Button loading feedback:** Disable immediately on click (preventing double charges or duplicate submissions), lock button width so nothing shifts, and pair a compact spinner with an active-tense label (`"Creating workspace..."`, `"Sending invoice..."`). Never replace text with a bare spinner.

### UX Writing & Micro-Copy Rules

Words are half the interface. Plain, warm language reduces support tickets and user hesitation:

- **Verb + Noun button labels:** Always state the concrete action and object (`"Create project"`, `"Send invoice"`, `"Download PDF report"`). Ban vague defaults (`"Submit"`, `"Proceed"`, `"Click here"`, `"Let's go!"`, `"Get started"`).
- **Clarity over cleverness:** Cute or witty copy confuses non-technical users at critical gates. Keep headings, nav links, and form actions direct.
- **Human terms over system internals:** `"Team members"` not `"Users"`; `"Client files"` not `"Assets"`; `"Billing history"` not `"Ledger"`.
- **Proactive helper text:** Show expected formats calmly beneath inputs (`"We'll send booking confirmations here"`, `"Include country code if outside the US"`) before validation triggers.
- **Tone matching by state:**
  - *Success:* Concise, warm reassurance (`"Your clinic profile is live."`)
  - *Error:* Calm, blame-free, solution-first (`"We couldn't reach your bank right now. Your details weren't charged — please try again in a moment."`)
  - *Loading (> 2s):* Honest context (`"Generating your monthly summary..."`)
- **Explicit destructive consequences:** Never ask `"Are you sure?"`. State exactly what disappears: `"Delete 'Q4 Tax Export'? This permanently removes the report and 14 attached receipts. This cannot be undone."` Label the destructive button explicitly (`"Delete report"`).

---

## Forms and Input Behavior

Forms are the highest-friction moment for non-technical users. Design every field to minimize cognitive effort:

### Form Structure

- **Visible labels above every input — zero exceptions.** `placeholder` text vanishes on focus and fails accessibility; use `placeholder` strictly for subtle example formatting (`"e.g., elena@harborclinic.com"`).
- **Single-column layouts:** Stick to one vertical column on mobile and most client forms (`max-w-md` or `max-w-lg`) so eyes scan straight down without Z-zigzags.
- **Chunking & progressive disclosure (Miller's Law):** Never drop 12 fields onto one page. Limit visible fields per step/card to <= 5; group related inputs (`gap-4` within groups, `gap-6` between sections); break longer workflows into stepped onboarding screens.
- **Mark `"(optional)"` instead of `*`:** Most non-technical users do not reliably know what a red asterisk means. Label optional fields explicitly (`"Company phone (optional)"`).
- **Format grouped inputs:** Auto-format phone numbers, credit cards, and verification codes into readable 3–4 digit chunks as the user types.

### Validation Timing & Field States

- **Validate on blur (`mode: "onTouched"` / `onBlur`), never aggressively on first keystroke.** Flagging `"Invalid email"` while the user has only typed `"el"` feels hostile. Once a field has errored, re-validate live on change so the red warning clears the instant they fix it.
- **Constructive password feedback:** Show positive progress (`"At least 8 characters ✓"`) rather than shouting red warnings prematurely.
- **On submit error recovery:** Validate all fields, scroll smoothly to the first invalid control, focus it programmatically, and render a concise summary banner above the submit button if multiple fields need attention.
- **iOS zoom prevention:** Enforce `text-base` (`16px` minimum) on mobile inputs (`text-base md:text-sm`) so Safari never awkwardly zooms into the viewport on tap.
- **Rich selectors:** Use native `<select>` only for <= 5 simple choices; use a searchable Combobox for longer lists (countries, clinics, team members); offer quick calendar presets (`"Today"`, `"Last 7 days"`, `"This month"`) on date range filters.

---

## Multi-Step Flows and Onboarding

- **Honest progress tracking:** Show `"Step 2 of 4"` plus a smooth visual progress bar (`tabular-nums`). Never spring surprise bonus steps after advertising `"3 quick steps"`.
- **One decision per screen:** Never ask for team invites, billing plan, and timezone on the same onboarding view. Explain briefly *why* each question helps (`"We use your clinic hours to block off closed days on your public booking link"`).
- **Persistent Back & transparent Skip:** Never lock previous steps; label optional steps clearly (`"Skip for now — you can set this later"`).
- **Arrival completion state:** Summarize everything configured (`"Your schedule is ready for patients"`), show a calm milestone celebration (check animation or subtle confetti only if `prefers-reduced-motion` allows), and offer one unmistakable CTA into the live app.

---

## Loading, Empty, Error, and Success States

### Loading States
- **Shape-matched skeletons:** Render `animate-pulse bg-muted` blocks whose geometry and border radius mirror the real cards, text lines, and avatar circles to prevent jarring layout jumps.
- **Long fetches (> 2s / > 10s):** Surface reassuring status (`"Still loading your annual report..."`), and after 10 seconds offer a clean `"Retry"` button instead of spinning forever.

### Empty States (3 Required Questions)
Every empty state must answer: **(1) What is missing**, **(2) Why it is empty**, and **(3) What single button resolves it**.
- *Bad:* `"No data found."`
- *Good:* Illustration/icon in `rounded-lg bg-muted` badge + `"No invoices sent yet"` + `"Create your first invoice to collect card or bank payments online."` + `"Create first invoice"` button.
- *Search zero-results:* `"No clients matched 'Martnez'. Check spelling or clear filters to view all 48 clients."` + `"Clear search"` button.

### Error States
- **Plain language + recovery button:** Replace `"403 Forbidden"` or `"ERR_NETWORK"` with `"You don't have permission to view billing settings. Ask your clinic owner to grant billing access."` + `"Back to dashboard"` or `"Try again"`.
- **Placement:** Field validation directly under the input (`text-sm text-destructive`); form submission failure in an `Alert` right above the submit button; non-critical draft errors in a dismissible toast.

### Success States
- **Proximity confirmation:** Show inline `"Saved"` checkmarks directly next to form Save buttons; swap completed single-use forms (e.g., contact/demo request) into a clear confirmation panel; dedicate a full confirmation page (not just a transient toast) after checkout or account creation.

---

## Dialogs, Drawers, Overlays & Scroll Containment

- **Dialogs (`max-w-md` / `max-w-lg`):** Focused tasks (rename, delete confirm, quick create). Cancel on left, primary/destructive action on right. On destructive confirmations, set initial focus on **Cancel** so accidental Enter presses stay safe.
- **Drawers (`Sheet`):** Multi-field inspectors or detail views — slide from right on desktop, slide from bottom as a mobile bottom-sheet (`rounded-t-2xl`) on narrow screens with swipe-to-dismiss when supported (`prefers-reduced-motion` safe).
- **Scroll containment (`overscroll-behavior: contain`):** Always apply `overscroll-contain` on scrollable modals, side drawers, dropdown menus, and chat containers so scrolling past the bottom never pulls or bounces the page behind it.
- **Toasts (`sonner`):** One short sentence (`"Appointment reminder sent to Maya"`), bottom-right on desktop, bottom-center on mobile, 4–5s for success, 6–8s with manual dismiss (`closeButton`) for errors.

---

## Dark Mode Interaction Considerations

- **Visible focus rings on dark cards:** Use `focus-visible:ring-2 focus-visible:ring-ring focus-visible:ring-offset-2 focus-visible:ring-offset-background` so active outlines never vanish against dark charcoal containers.
- **Tuned hover & selected tints:** Avoid stark white hover flashes in dark mode (`hover:bg-white/5` or `hover:bg-muted/70`); style active nav/tab selections with soft brand tints (`bg-primary/15 text-primary` or subtle bright border) rather than solid glowing blocks.
- **Theme-safe toasts & callouts:** Use semantic tokens (`bg-card`, `text-foreground`, `border-border`, or Sonner `richColors` verified in dark mode) rather than light-only pastel alerts with unreadable light-mode gray text.
- **Accessible theme switching:** Place the Light / Dark / System switcher consistently in Settings and/or the user/header menu with clear icon + text labels.

---

## Mobile Touch & Keyboard Accessibility Deep Dive

### Mobile Touch Behavior
- **44×44px minimum target area:** Enforce `min-h-11 min-w-11` (`44px`) on buttons, icon triggers, checkboxes, switches, and nav links — using extra invisible padding when an icon looks compact visually.
- **>= 8px target spacing:** Prevent accidental taps between `"Cancel"` and `"Delete"` or row action icons.
- **Responsive table reflow:** Transform dense desktop tables into clean stacked cards on `< 768px` viewports; never introduce page-wide horizontal overflow (`320px` safe).
- **iOS input zoom & safe areas:** Minimum `16px` font size on mobile inputs and `env(safe-area-inset-bottom)` clearance on sticky bottom bars.

### Keyboard & Screen Reader Accessibility
- **Skip link:** Provide a visually hidden `"Skip to main content"` link (`sr-only focus:not-sr-only`) as the first focusable element in marketing and dashboard layouts.
- **Logical tab order & focus trapping:** Tab navigation must strictly follow visual reading order; modals and drawers must trap focus while open and restore focus to the triggering button when closed; `Escape` must dismiss overlays (unless dirty form changes warrant a discard confirmation).
- **Arrow-key navigation:** Use Radix primitives (`Tabs`, `RadioGroup`, `Select`, `DropdownMenu`) so arrow keys, `Home`/`End`, and typeahead work natively without breaking expected patterns.
- **Live announcements:** Place `aria-live="polite"` on dynamic inline error regions, toast status messages, and filter result counts (`"Showing 12 of 48 appointments"`).
- **Contrast & non-color cues:** Verify >= 4.5:1 (body) and >= 3:1 (large text & UI icons/borders) in both light and dark modes; never rely on red/green alone without icon/text labels.

---

## Performance-Aware Interactions

- **Debounce search & filter inputs (250–300ms):** Prevent firing redundant API fetches or filtering lag on every keystroke while keeping UI typing instant.
- **Optimistic UI for everyday toggles:** Favorites, status switches, notification checkboxes, and quick edits should reflect immediately on click and roll back smoothly with a clear retry message if the server fails.
- **Virtualize large lists (100+ rows):** Use pagination or windowing (`@tanstack/react-virtual`) rather than rendering 1,000 DOM rows onto a client phone browser.
- **Prefetch predictable routes:** Use Next.js `<Link prefetch>` on sidebar nav and primary conversion CTAs so transitions feel instant.

---

## Acceptance Checklist

- [ ] Every CTA names Verb + Noun outcome, fits on one line, and avoids conflicting duplicate labels
- [ ] Primary CTA and trust proof sit cleanly above the fold and adjacent to pricing/checkout friction
- [ ] Every input has a visible `<label>`, blur-first validation, `16px` mobile sizing, and plain-language errors
- [ ] Loading skeletons, 3-part empty states, calm error recovery, and near-action success feedback are complete
- [ ] Modals/drawers trap focus, close on Escape, restore focus, and enforce `overscroll-contain`
- [ ] All touch targets >= 44×44px with >= 8px gaps; zero horizontal scroll down to 320px
- [ ] Keyboard flow, skip link, `aria-live` errors, and light/dark `focus-visible` rings verified in a browser
