#!/usr/bin/env python3
"""Scan a client-facing frontend project for product design signals, dark mode readiness,
design psychology compliance, performance hygiene, and AI-slop risks."""

from __future__ import annotations

import argparse
import json
import os
import re
from collections import Counter
from pathlib import Path
from typing import Any

EXCLUDE_DIRS = {
    ".git", ".next", ".nuxt", ".output", ".svelte-kit",
    "build", "coverage", "dist", "node_modules", "out", "target",
}

UI_EXTENSIONS = {
    ".astro", ".css", ".html", ".js", ".jsx", ".mdx",
    ".scss", ".svelte", ".ts", ".tsx", ".vue",
}

MARKUP_EXTENSIONS = {".astro", ".html", ".jsx", ".mdx", ".svelte", ".tsx", ".vue"}
CSS_EXTENSIONS = {".css", ".scss"}

STACK_DEPS = {
    "next": "Next.js",
    "vite": "Vite",
    "react": "React",
    "tailwindcss": "Tailwind CSS",
    "@tailwindcss/postcss": "Tailwind CSS v4",
    "@radix-ui/react-dialog": "Radix UI",
    "class-variance-authority": "CVA",
    "lucide-react": "lucide-react",
    "@phosphor-icons/react": "Phosphor Icons",
    "@heroicons/react": "Heroicons",
    "react-hook-form": "React Hook Form",
    "zod": "Zod",
    "framer-motion": "Framer Motion",
    "motion": "Motion",
    "canvas-confetti": "canvas-confetti",
    "sonner": "sonner",
    "next-themes": "next-themes",
    "next-auth": "NextAuth",
    "@auth/core": "Auth.js",
    "stripe": "Stripe",
    "@stripe/stripe-js": "Stripe.js",
    "recharts": "Recharts",
    "cmdk": "cmdk",
    "resend": "Resend",
    "simple-icons": "simple-icons",
}

# Signals that indicate client-facing product work.
# Anchored with \b where needed to avoid substring false positives ("Get started" != "star").
SIGNAL_PATTERNS = {
    "background_images": re.compile(
        r'background-image|bg-\[url\(|<Image[^>]+fill|object-cover|object-contain',
        re.IGNORECASE,
    ),
    "image_overlays": re.compile(
        r'bg-black/|bg-white/|bg-stone-950/|from-black|to-black|from-stone-950|from-white|to-white',
    ),
    "trust_signals": re.compile(
        r'\btestimonials?\b|\btestified\b|\breviews?\b|\bratings?\b|\btrusted\s+by\b'
        r'|\bcustomer\s+(?:logos?|stories|quotes?)\b|\bsecurity\b|\bencrypt(?:ed|ion)?\b'
        r'|\bsoc\s?2\b|\bgdpr\b|\bhipaa\b|\bguarantees?\b|\bmoney.?back\b'
        r'|\b\d(?:\.\d)?\s*(?:out of\s*5|stars?)\b',
        re.IGNORECASE,
    ),
    "onboarding": re.compile(
        r'\bonboard(?:ing)?\b|\bwizards?\b|\bgetting.?started\b|\bsetup.?wizard\b'
        r'|\bStepIndicator\b|\bStepper\b|\bcurrentStep\b|\bstep\s*\d+\s*(?:of|/)\s*\d+'
        r'|\bwelcome.?screen\b',
        re.IGNORECASE,
    ),
    "pricing": re.compile(
        r'\bpricing\b|\btiers?\b|\bsubscriptions?\b|\bbilling\b|\bcheckout\b'
        r'|\bstripe\b|\bpayment.?intent\b|\bper.?month\b|\bmonthly.?plan\b'
        r'|\b(?:choose|select|pick|your|current)\s+plan\b|\bplans?\s*(?:page|card|tier|grid)\b',
        re.IGNORECASE,
    ),
    "auth": re.compile(
        r'\bsign.?in\b|\bsign.?up\b|\blog.?in\b|\blog.?out\b|\bsignOut\b'
        r'|\bforgot.?password\b|\breset.?password\b|\bauth(?:entication)?\b',
        re.IGNORECASE,
    ),
    "cta_patterns": re.compile(
        r'\bstart.?free\b|\btry.?free\b|\bbook.?demo\b|\bfree.?trial\b'
        r'|\bcreate\s+(?:your\s+)?(?:first|free|account|project)\b|\bwatch\s+(?:a\s+)?demo\b',
        re.IGNORECASE,
    ),
    "forms": re.compile(
        r'useForm|FormField|FormLabel|FormMessage|handleSubmit|zodResolver',
    ),
    "empty_states": re.compile(
        r'empty.?state|\bno results\b|\bno data\b|\bnothing here\b|\bcreate (?:your )?first\b',
        re.IGNORECASE,
    ),
    "loading_states": re.compile(
        r'\bskeleton\b|\banimate-pulse\b|\bisLoading\b|\bisFetching\b',
    ),
    "success_states": re.compile(
        r'\bconfetti\b|\bcelebration\b|\bcongratulations\b|\bwell done\b'
        r'|\bCheckCircle\b|\bsuccess(?:Page|Screen|State)\b',
        re.IGNORECASE,
    ),
    "illustrations": re.compile(
        r'\bundraw\b|\bstoryset\b|\bhumaaans\b|\bopendoodles\b|\billustration',
        re.IGNORECASE,
    ),
    "mobile_patterns": re.compile(
        r'bottom-nav|tab.?bar|bottom.?sheet|safe-area',
        re.IGNORECASE,
    ),
    "accessibility": re.compile(
        r'aria-|focus-visible|prefers-reduced-motion|sr-only',
        re.IGNORECASE,
    ),
}

# AI-slop and developer-tool tells — 18 signals in total.
# Note: `identical_feature_icons` (e.g., using the exact same <Star /> or <Zap /> icon
# on every feature card) requires semantic inspection of rendered feature arrays.
EXCESSIVE_RADIUS_RE = re.compile(
    r'(?<![\w-])rounded-(?:3xl|4xl|\[[2-9](?:\.\d+)?rem\]|\[(?:2[4-9]|3\d|[4-9]\d)px\])(?![\w-])'
)

AI_SLOP_PATTERNS = {
    "sparkle_magic_icons": re.compile(
        r'\bSparkles?\b|\bSparkleIcon\b|\bWandIcon\b|\bMagicWand\b|\bwand-2\b|\bsparkle',
        re.IGNORECASE,
    ),
    "generic_copy": re.compile(
        r'\bseamless(?:ly)?\b|\bpowerful solution\b|\bnext.?generation\b|\bAI-powered\b'
        r'|\bgame.?changer\b|\brevolutionary\b|\bcutting.?edge\b|\bsupercharge\b'
        r'|\bunleash\b|\belevate your\b|\bin today\'s fast.?paced world\b',
        re.IGNORECASE,
    ),
    "generic_hero_copy": re.compile(
        r'\bdiscover the power of\b|\bunlock your potential\b|\btransform the way you\b'
        r'|\bthe future of\b|\breimagine how you\b|\brevolutionize your\b',
        re.IGNORECASE,
    ),
    "purple_indigo_as_primary": re.compile(
        r'\b(?:bg|text|from|to|via|border|ring|fill|stroke)-(?:violet|purple|indigo|fuchsia)-'
        r'(?:300|400|500|600|700|800|900|950)\b',
    ),
    "glassmorphism": re.compile(
        r'\bbackdrop-blur-(?:md|lg|xl|2xl|3xl)\b',
    ),
    "excessive_radius": EXCESSIVE_RADIUS_RE,
    "orbs_blobs": re.compile(
        r'\borbs?\b|\bbokeh\b|\bblur-3xl\b|\bconic-gradient\b',
        re.IGNORECASE,
    ),
    "lorem_ipsum": re.compile(
        r'lorem ipsum|dolor sit amet',
        re.IGNORECASE,
    ),
    "placeholder_cta_copy": re.compile(
        r'>\s*(?:click here|submit)\s*<',
        re.IGNORECASE,
    ),
    "placeholder_testimonials": re.compile(
        r'\b(?:Jane Doe|John Smith|Alex Johnson|Sarah Johnson|Jane Smith|Sarah M\.)\b',
    ),
    "fake_round_metrics": re.compile(
        r'\b\d{2,3},000\+\s*(?:users|teams|customers|companies)\b|\b99\.9+%\s*uptime\b'
        r'|\b4\.9\s*(?:stars|/5)\b',
        re.IGNORECASE,
    ),
    "neon_glow": re.compile(
        r'\bshadow-\[[^\]]*rgba\([^)]*\b0?\.\d+[^)]*\)\s*\]|\bdrop-shadow-\['
        r'|\bglow-(?:sm|md|lg|xl)\b|\bneon\b',
        re.IGNORECASE,
    ),
    "lazy_scale_hover": re.compile(
        r'\bhover:(?:scale-(?:105|110)|-translate-y-[12])\b',
    ),
    "uniform_transition_all": re.compile(
        r'\btransition-all\b',
    ),
    "decorative_live_dots": re.compile(
        r'animate-ping[^\n<]{0,100}(?:\bLIVE\b|All systems operational)'
        r'|(?:\bLIVE\b|All systems operational)[^\n]{0,100}animate-ping',
        re.IGNORECASE,
    ),
    "developer_tool_signals": re.compile(
        r'\btracking-widest\b[^\n]{0,40}\buppercase\b'
        r'|\buppercase\b[^\n]{0,40}\btracking-widest\b'
        r'|⌘\s*K',
    ),
    "mono_as_chrome": re.compile(
        r'<(?:Button|button|a|Link|Badge|h[1-4])\b[^>]*\bfont-mono\b'
        r'|className=["\'][^"\']*\bfont-mono\b[^"\']*\b(?:uppercase|tracking-(?:wide|wider|widest))\b'
        r'|className=["\'][^"\']*\b(?:uppercase|tracking-(?:wide|wider|widest))\b[^"\']*\bfont-mono\b',
    ),
    "stock_or_placeholder_photos": re.compile(
        r'images\.unsplash\.com|source\.unsplash\.com|images\.pexels\.com|cdn\.pixabay\.com|upload\.wikimedia\.org|picsum\.photos|placehold\.co'
        r'|via\.placeholder\.com|placeholder\.com|loremflickr\.com|pravatar\.cc|ui-avatars\.com',
        re.IGNORECASE,
    ),
}

CODE_BLOCK_RE = re.compile(
    r'<pre\b[^>]*>.*?</pre>|<code\b[^>]*>.*?</code>',
    re.DOTALL | re.IGNORECASE,
)

# Conversion and interaction patterns specific to client apps
CONVERSION_PATTERNS = {
    "social_login": re.compile(r'\bgoogle.?auth\b|\bgithub.?auth\b|\bapple.?auth\b|\boauth\b|\bsso\b', re.IGNORECASE),
    "pricing_toggle": re.compile(r'\bbilling.?toggle\b|\bper.?year\b|\bannually\b|\bmonthly.?annual\b', re.IGNORECASE),
    "trust_near_cta": re.compile(r'\bno.?credit.?card\b|\bcancel.?anytime\b|\bmoney.?back\b|\bfree.?trial\b', re.IGNORECASE),
    "confirmation_dialog": re.compile(r'\bAlertDialog\b|\bConfirmDialog\b', re.IGNORECASE),
    "mobile_nav": re.compile(r'\bBottomNav\b|\bTabBar\b|\bMobileNav\b|\bbottom.?navigation\b', re.IGNORECASE),
    "progress_indicator": re.compile(r'\bStepIndicator\b|\bStepper\b|\bcurrentStep\b|\bstep\s*\d+\s*(?:of|/)\s*\d+', re.IGNORECASE),
    "form_validation": re.compile(r'\bFormMessage\b|\bfieldState\b|\berrorMessage\b'),
    "responsive_images": re.compile(r'\bsizes=|next/image|loading="(?:lazy|eager)"', re.IGNORECASE),
    "sticky_cta": re.compile(r'(?:sticky|fixed)[^"\n]*(?:bottom-0|top-0)[^"\n]*|sticky.?cta', re.IGNORECASE),
    "exit_intent": re.compile(r'\bexit.?intent\b|\bmouseleave\b', re.IGNORECASE),
    "ab_test_signals": re.compile(r'\bposthog\b|\bstatsig\b|\bgrowthbook\b|\bab.?test\b|\bsplit.?test\b', re.IGNORECASE),
}

# Dark mode readiness regexes
DARK_CLASS_RE = re.compile(r'\.dark\b|\[data-theme=["\']dark["\']\]|\bdark:')
COLOR_SCHEME_RE = re.compile(r'prefers-color-scheme|color-scheme\s*:|light-dark\(')
THEME_TOKEN_RE = re.compile(r'--(?:background|foreground|primary|card|border|muted)\s*:')
THEME_TOGGLE_RE = re.compile(r'\buseTheme\b|\bsetTheme\b|\bThemeProvider\b|\bnext-themes\b|\bThemeToggle\b')
HARDCODED_BW_RE = re.compile(r'(?<![\w:-])(?:bg-white|bg-black|text-black|text-white)\b')

# Design psychology & typography craft regexes
NAV_BLOCK_RE = re.compile(r'<nav\b[^>]*>.*?</nav>', re.DOTALL | re.IGNORECASE)
NAV_ITEM_RE = re.compile(r'<(?:Link|a|NavigationMenuLink)\b')
FORM_FIELD_RE = re.compile(r'<(?:input|textarea|select|Input|Textarea|Select)\b')
PRICING_SURFACE_RE = re.compile(
    r'\bpricing\b|\bper\s*/?\s*month\b|\bbilled (?:monthly|annually)\b|\b(?:choose|select) (?:your |a )?plan\b',
    re.IGNORECASE,
)
AUTH_SURFACE_RE = re.compile(r'\bsign[\s-]?in\b|\bsign[\s-]?up\b|\blog[\s-]?in\b', re.IGNORECASE)
FOOTER_BLOCK_RE = re.compile(r'<footer\b[^>]*>.*?</footer>', re.DOTALL | re.IGNORECASE)
SECTION_TAG_RE = re.compile(r'<section\b')
PRIMARY_BTN_RE = re.compile(
    r'<Button\b(?![^>]*variant=["\'](?:outline|ghost|secondary|link|destructive)["\'])'
    r'|<(?:button|Link|a)\b[^>]*className=["\'][^"\']*\bbg-(?:primary|white|stone-900|zinc-900)\b'
)
CRAFT_PATTERNS = {
    "tabular_nums": re.compile(r'\btabular-nums\b'),
    "text_balance": re.compile(r'\btext-balance\b'),
    "text_pretty": re.compile(r'\btext-pretty\b'),
    "overscroll_contain": re.compile(r'\boverscroll-contain\b'),
    "scroll_margin": re.compile(r'\bscroll-mt-\d+\b|scroll-margin-top'),
}

# Performance signal regexes
NEXT_IMAGE_RE = re.compile(r'from\s+["\']next/image["\']|<Image\b')
RAW_IMG_RE = re.compile(r'<img\b')
LAZY_LOADING_RE = re.compile(r'loading=["\']lazy["\']')
NEXT_FONT_RE = re.compile(r'from\s+["\']next/font/')
CDN_FONT_RE = re.compile(r'https?://fonts\.googleapis\.com|https?://use\.typekit\.net')
PRIORITY_IMG_RE = re.compile(
    r'<Image\b[^>]*\bpriority\b(?![a-zA-Z0-9_-])|fetchPriority=["\']high["\']|loading=["\']eager["\']',
)

HEX_RE = re.compile(r'#[0-9a-fA-F]{3,8}\b')
RADIUS_RE = re.compile(r'\brounded(?:-(?:[trblse]{1,2}-)?(?:none|sm|md|lg|xl|2xl|3xl|4xl|full|\[[^\]]+\]))?\b')


def ai_slop_hits(text: str) -> Counter:
    """Count AI-slop signals, ignoring font-mono that lives inside code or pre."""
    visible = CODE_BLOCK_RE.sub(" ", text)
    hits: Counter = Counter()
    for name, pattern in AI_SLOP_PATTERNS.items():
        count = len(pattern.findall(visible))
        if count:
            hits[name] = count
    return hits


def iter_files(root: Path, max_files: int) -> tuple[list[Path], bool]:
    """Collect UI files under *root*, pruning excluded directories before descending.
    Returns the collected files and whether the max_files limit truncated the walk."""
    files: list[Path] = []
    for dirpath, dirs, filenames in os.walk(root):
        dirs[:] = sorted(d for d in dirs if d not in EXCLUDE_DIRS)
        current = Path(dirpath)
        for name in sorted(filenames):
            if len(files) >= max_files:
                return files, True
            path = current / name
            if path.suffix in UI_EXTENSIONS:
                files.append(path)
    return files, False


def read_text(path: Path) -> str:
    try:
        return path.read_text(encoding="utf-8", errors="ignore")
    except OSError:
        return ""


def read_package(root: Path) -> tuple[dict[str, str], dict[str, str]]:
    package_path = root / "package.json"
    if not package_path.exists():
        return {}, {}
    try:
        data = json.loads(package_path.read_text(encoding="utf-8"))
    except (OSError, json.JSONDecodeError):
        return {}, {}
    if not isinstance(data, dict):
        return {}, {}
    deps = {**(data.get("dependencies") or {}), **(data.get("devDependencies") or {})}
    scripts = data.get("scripts") or {}
    return deps, scripts


def score_file(text: str, is_primitive: bool = False) -> int:
    """Rank a file by design attention needed, weighting AI-slop hits 3x outside UI primitives."""
    score = sum(len(p.findall(text)) for p in SIGNAL_PATTERNS.values())
    if not is_primitive:
        score += sum(3 * c for c in ai_slop_hits(text).values())
    return score


def analyze(root: Path, max_files: int) -> dict[str, Any]:
    root = root.resolve()
    deps, scripts = read_package(root)
    files, truncated = iter_files(root, max_files)

    signal_counts: Counter = Counter()
    conversion_counts: Counter = Counter()
    ai_slop_counts: Counter = Counter()
    craft_counts: Counter = Counter()
    colors: Counter = Counter()
    radii: Counter = Counter()
    top_files: list[tuple[int, Path]] = []

    file_groups: dict[str, set[str]] = {
        "background_images": set(),
        "trust": set(),
        "onboarding": set(),
        "auth": set(),
        "pricing": set(),
        "illustrations": set(),
        "ai_slop": set(),
        "missing_labels": set(),
    }

    # Dark mode readiness accumulators
    dark_class_hits = 0
    color_scheme_hits = 0
    theme_token_hits = 0
    theme_toggle_hits = 0
    hardcoded_bw_files: list[tuple[int, str]] = []

    # Design psychology accumulators
    nav_crowding_files: list[dict[str, Any]] = []
    long_form_files: list[dict[str, Any]] = []
    total_primary_ctas = 0
    total_sections = 0
    trust_near_cta_files: set[str] = set()
    friction_missing_trust_files: set[str] = set()

    # Performance accumulators
    next_image_hits = 0
    raw_img_files: set[str] = set()
    lazy_img_hits = 0
    priority_img_hits = 0
    next_font_hits = 0
    cdn_font_files: set[str] = set()

    for file_path in files:
        text = read_text(file_path)
        if not text:
            continue

        rel = str(file_path.relative_to(root))
        is_markup = file_path.suffix in MARKUP_EXTENSIONS
        is_css = file_path.suffix in CSS_EXTENSIONS
        rel_parts_set = set(file_path.relative_to(root).parts[:-1])
        is_primitive = bool({"ui", "primitives"} & rel_parts_set)

        for name, pattern in SIGNAL_PATTERNS.items():
            matches = len(pattern.findall(text))
            signal_counts[name] += matches
            if not is_primitive:
                if matches and name in ("trust_signals", "onboarding", "auth", "pricing", "illustrations"):
                    key = "trust" if name == "trust_signals" else name
                    file_groups[key].add(rel)
                if matches and name == "background_images":
                    file_groups["background_images"].add(rel)

        for name, pattern in CONVERSION_PATTERNS.items():
            conversion_counts[name] += len(pattern.findall(text))

        if not is_primitive:
            for name, count in ai_slop_hits(text).items():
                ai_slop_counts[name] += count
                file_groups["ai_slop"].add(rel)

        for name, pattern in CRAFT_PATTERNS.items():
            craft_counts[name] += len(pattern.findall(text))

        colors.update(HEX_RE.findall(text))
        radii.update(RADIUS_RE.findall(text))

        score = score_file(text, is_primitive=is_primitive)
        if score and not is_primitive:
            top_files.append((score, file_path))

        # Missing visible labels on form controls
        has_input = re.search(r'<(?:input|Input|textarea|Textarea|select|Select)\b', text)
        has_label = re.search(r'<(?:FormLabel|Label|label)\b|\bhtmlFor=|aria-label(?:ledby)?=', text)
        if file_path.suffix in {".tsx", ".jsx"} and not is_primitive and has_input and not has_label:
            file_groups["missing_labels"].add(rel)

        # Dark mode readiness checks
        dark_class_hits += len(DARK_CLASS_RE.findall(text))
        color_scheme_hits += len(COLOR_SCHEME_RE.findall(text))
        if is_css:
            theme_token_hits += len(THEME_TOKEN_RE.findall(text))
        theme_toggle_hits += len(THEME_TOGGLE_RE.findall(text))
        if is_markup and not is_primitive:
            bw_count = len(HARDCODED_BW_RE.findall(text))
            if bw_count >= 3:
                hardcoded_bw_files.append((bw_count, rel))

        # Design psychology checks (markup files, skip ui primitives)
        if is_markup and not is_primitive:
            if "footer" not in rel.lower():
                header_scope = FOOTER_BLOCK_RE.sub(" ", text)
                for nav_block in NAV_BLOCK_RE.findall(header_scope):
                    nav_count = len(NAV_ITEM_RE.findall(nav_block))
                    if nav_count > 8:
                        nav_crowding_files.append({"path": rel, "nav_items": nav_count})

            field_count = len(FORM_FIELD_RE.findall(text))
            is_settings = "settings" in rel.lower()
            if field_count > 12 and not is_settings and not SIGNAL_PATTERNS["onboarding"].search(text):
                long_form_files.append({"path": rel, "fields": field_count})

            total_sections += len(SECTION_TAG_RE.findall(text))
            total_primary_ctas += len(PRIMARY_BTN_RE.findall(text))

            on_pricing = bool(PRICING_SURFACE_RE.search(text))
            on_auth = bool(AUTH_SURFACE_RE.search(text))
            has_trust = bool(
                SIGNAL_PATTERNS["trust_signals"].search(text)
                or CONVERSION_PATTERNS["trust_near_cta"].search(text)
            )
            if (on_pricing or on_auth) and has_trust:
                trust_near_cta_files.add(rel)
            elif (on_pricing or on_auth) and not has_trust:
                friction_missing_trust_files.add(rel)

        # Performance signals
        if is_markup:
            next_image_hits += len(NEXT_IMAGE_RE.findall(text))
            if RAW_IMG_RE.search(text):
                raw_img_files.add(rel)
            lazy_img_hits += len(LAZY_LOADING_RE.findall(text))
            priority_img_hits += len(PRIORITY_IMG_RE.findall(text))
            next_font_hits += len(NEXT_FONT_RE.findall(text))
            if CDN_FONT_RE.search(text):
                cdn_font_files.add(rel)

    detected_stack = sorted({label for dep, label in STACK_DEPS.items() if dep in deps})
    top_files.sort(reverse=True, key=lambda item: item[0])
    hardcoded_bw_files.sort(reverse=True)

    # One glass bar is allowed; more than one is flagged.
    if ai_slop_counts["glassmorphism"] == 1:
        del ai_slop_counts["glassmorphism"]

    total_slop_hits = sum(ai_slop_counts.values())
    total_positive_signals = (
        sum(signal_counts.values())
        + sum(conversion_counts.values())
        + sum(craft_counts.values())
    )

    dark_mode_readiness = {
        "has_dark_class": dark_class_hits > 0,
        "dark_class_hits": dark_class_hits,
        "has_color_scheme": color_scheme_hits > 0,
        "has_theme_tokens": theme_token_hits >= 3,
        "theme_token_count": theme_token_hits,
        "has_theme_toggle": theme_toggle_hits > 0,
        "potential_contrast_issues": [
            {"path": p, "hardcoded_bw_classes": c} for c, p in hardcoded_bw_files[:8]
        ],
    }

    design_psychology = {
        "cta_to_section_ratio": round(total_primary_ctas / max(total_sections, 1), 2),
        "primary_ctas_detected": total_primary_ctas,
        "sections_detected": total_sections,
        "nav_crowding_files": nav_crowding_files[:6],
        "long_form_files": long_form_files[:6],
        "trust_near_cta_files": sorted(trust_near_cta_files)[:8],
        "friction_missing_trust_files": sorted(friction_missing_trust_files)[:8],
        "craft_signals": dict(craft_counts.most_common()),
    }

    performance_signals = {
        "uses_next_image": next_image_hits > 0,
        "next_image_count": next_image_hits,
        "raw_img_files": sorted(raw_img_files)[:8],
        "has_lazy_loading": lazy_img_hits > 0,
        "has_priority_images": priority_img_hits > 0,
        "uses_next_font": next_font_hits > 0,
        "cdn_font_files": sorted(cdn_font_files)[:6],
    }

    quick_wins = build_quick_wins(
        ai_slop_counts=ai_slop_counts,
        missing_labels=sorted(file_groups["missing_labels"]),
        dark_mode=dark_mode_readiness,
        psychology=design_psychology,
        performance=performance_signals,
    )

    return {
        "root": str(root),
        "files_scanned": len(files),
        "truncated": truncated,
        "detected_stack": detected_stack,
        "scripts": {
            k: scripts[k]
            for k in sorted(scripts)
            if k in {"dev", "build", "test", "lint", "typecheck", "check"}
        },
        "summary": {
            "total_ai_slop_hits": total_slop_hits,
            "total_positive_signals": total_positive_signals,
        },
        "quick_wins": quick_wins,
        "signals": dict(signal_counts.most_common()),
        "conversion_surfaces": dict(conversion_counts.most_common()),
        "ai_slop_risks": dict(ai_slop_counts.most_common()),
        "dark_mode_readiness": dark_mode_readiness,
        "design_psychology": design_psychology,
        "performance_signals": performance_signals,
        "radii": radii.most_common(12),
        "colors": colors.most_common(12),
        "top_ui_files": [
            {"score": s, "path": str(p.relative_to(root))}
            for s, p in top_files[:12]
        ],
        "background_image_files": sorted(file_groups["background_images"])[:10],
        "trust_files": sorted(file_groups["trust"])[:10],
        "onboarding_files": sorted(file_groups["onboarding"])[:8],
        "auth_files": sorted(file_groups["auth"])[:8],
        "pricing_files": sorted(file_groups["pricing"])[:8],
        "illustration_files": sorted(file_groups["illustrations"])[:8],
        "ai_slop_risk_files": sorted(file_groups["ai_slop"])[:12],
        "missing_label_risk_files": sorted(file_groups["missing_labels"])[:8],
    }


def build_quick_wins(
    ai_slop_counts: Counter,
    missing_labels: list[str],
    dark_mode: dict[str, Any],
    psychology: dict[str, Any],
    performance: dict[str, Any],
) -> list[str]:
    """Identify the top 3 highest-impact design and UX improvements."""
    wins: list[str] = []

    slop_advice = {
        "sparkle_magic_icons": "Replace sparkle and wand icons with a plain description of what the feature does.",
        "generic_copy": "Rewrite slogan lines so they name the job and the outcome.",
        "generic_hero_copy": "Rewrite the hero so a new visitor can tell what the product does.",
        "purple_indigo_as_primary": "Recolor purple and indigo accents unless the brand actually uses them.",
        "glassmorphism": "Remove frosted panels that sit on top of gradients.",
        "excessive_radius": "Tighten oversized corners on cards and inputs back to the radius contract.",
        "orbs_blobs": "Remove decorative blur orbs behind the page content.",
        "lorem_ipsum": "Replace lorem ipsum with real copy.",
        "placeholder_cta_copy": "Rename buttons labeled Click here or Submit so they say what happens.",
        "placeholder_testimonials": "Remove invented customer names, or replace them with real customers.",
        "fake_round_metrics": "Remove round vanity metrics you cannot source.",
        "neon_glow": "Remove neon glows from cards and buttons.",
        "lazy_scale_hover": "Stop scaling cards on hover. Use a shadow or border change.",
        "uniform_transition_all": "Replace transition-all with the specific properties that should move.",
        "decorative_live_dots": "Remove decorative LIVE dots that are not a real connection status.",
        "developer_tool_signals": "Remove all-caps eyebrow labels and command-palette hints from the marketing UI.",
        "mono_as_chrome": "Take monospace off buttons, badges, and headings. Keep it on code and IDs.",
        "stock_or_placeholder_photos": "Download licensed photos into public/photos, record them in CREDITS.md, and remove hotlinked or placeholder URLs.",
    }
    if ai_slop_counts:
        top_slop, top_count = ai_slop_counts.most_common(1)[0]
        advice = slop_advice.get(top_slop, f"Review '{top_slop}'.")
        wins.append(f"{advice} ({top_count} hit(s) outside components/ui.)")
    if missing_labels:
        wins.append(f"Add a visible label to form controls in {len(missing_labels)} file(s) where no label was detected.")
    if psychology["long_form_files"]:
        wins.append(
            f"Group the fields in {len(psychology['long_form_files'])} long form(s), "
            "or step them if they are a first-run setup. Settings pages are not flagged."
        )
    if psychology["friction_missing_trust_files"]:
        wins.append(
            f"Put a true promise or a real customer next to the pricing or sign-in CTA in "
            f"{len(psychology['friction_missing_trust_files'])} file(s)."
        )
    if not dark_mode["has_theme_tokens"] and dark_mode["potential_contrast_issues"]:
        wins.append("Replace hardcoded white and black text with semantic colors before adding dark mode.")
    if performance["raw_img_files"]:
        wins.append(
            f"Check raw <img> tags in {len(performance['raw_img_files'])} file(s). "
            "Use next/image for content photos. Leave widget and blob previews alone."
        )
    if performance["cdn_font_files"]:
        wins.append("Load fonts with next/font instead of a Google Fonts or Typekit stylesheet link.")
    if not wins:
        wins.append("Verify mobile crops, 44x44px touch targets, and empty/error states in a live browser walkthrough.")

    return wins[:3]


def print_report(report: dict[str, Any]) -> None:
    sep = "-" * 64
    summary = report["summary"]

    print(f"\nProduct design audit: {report['root']}")
    print(f"Files scanned:        {report['files_scanned']}")
    if report.get("truncated"):
        print("                      (file limit reached; some files were skipped. Raise --max-files to scan all.)")
    stack = ", ".join(report["detected_stack"]) or "No known stack detected from package.json"
    print(f"Stack:                {stack}")
    print(
        f"Health summary:       {summary['total_ai_slop_hits']} AI-slop risk(s)  |  "
        f"{summary['total_positive_signals']} positive product/craft signal(s)"
    )

    if report["scripts"]:
        print("\nUseful scripts:")
        for name, cmd in report["scripts"].items():
            print(f"  {name}: {cmd}")

    if report["quick_wins"]:
        print(f"\n{sep}")
        print("QUICK WINS (TOP 3 HIGH-IMPACT IMPROVEMENTS)")
        print(sep)
        for idx, win in enumerate(report["quick_wins"], start=1):
            print(f"  {idx}. {win}")

    # AI slop section — printed early because it is urgent
    print(f"\n{sep}")
    if report["ai_slop_risks"]:
        print("WARNING: AI-GENERATED DESIGN RISKS -- fix before shipping")
        print(sep)
        for name, count in report["ai_slop_risks"].items():
            print(f"  {name:<32} {count:>4} occurrence(s)")
        if report["ai_slop_risk_files"]:
            print("\n  Files containing these signals:")
            for path in report["ai_slop_risk_files"]:
                print(f"    {path}")
    else:
        print("OK: No AI-slop signals detected.")
        print(sep)

    if report["missing_label_risk_files"]:
        print(f"\n{sep}")
        print("WARNING: FORM LABEL RISKS -- inputs may be missing visible labels")
        print(sep)
        for path in report["missing_label_risk_files"]:
            print(f"  {path}")

    # Dark mode readiness
    dm = report["dark_mode_readiness"]
    print(f"\n{sep}")
    print("DARK MODE READINESS")
    print(sep)
    print(f"  Theme tokens (--background/--primary):  {'YES' if dm['has_theme_tokens'] else 'NO'} ({dm['theme_token_count']} token definition(s))")
    print(f"  Dark class / variant (.dark / dark:):   {'YES' if dm['has_dark_class'] else 'NO'} ({dm['dark_class_hits']} occurrence(s))")
    print(f"  Native color-scheme / prefers-dark:     {'YES' if dm['has_color_scheme'] else 'NO'}")
    print(f"  Theme toggle / ThemeProvider:           {'YES' if dm['has_theme_toggle'] else 'NO'}")
    if dm["potential_contrast_issues"]:
        print("  Hardcoded white/black contrast risks:")
        for item in dm["potential_contrast_issues"]:
            print(f"    {item['path']}  ({item['hardcoded_bw_classes']} hardcoded bg/text white/black classes)")

    # Design psychology
    psy = report["design_psychology"]
    print(f"\n{sep}")
    print("DESIGN PSYCHOLOGY & CRAFT SIGNALS")
    print(sep)
    print(
        f"  CTA balance:                            {psy['primary_ctas_detected']} primary button(s) / "
        f"{psy['sections_detected']} section(s) (ratio {psy['cta_to_section_ratio']})"
    )
    if psy["nav_crowding_files"]:
        print("  Crowded header navigation (>8 links, footer nav ignored):")
        for item in psy["nav_crowding_files"]:
            print(f"    {item['path']}  ({item['nav_items']} links)")
    if psy["long_form_files"]:
        print("  Long forms (>12 inputs, settings and onboarding skipped):")
        for item in psy["long_form_files"]:
            print(f"    {item['path']}  ({item['fields']} fields)")
    if psy["friction_missing_trust_files"]:
        print("  Social proof gap — pricing/auth files lacking trust copy:")
        for path in psy["friction_missing_trust_files"]:
            print(f"    {path}")
    if psy["trust_near_cta_files"]:
        print(f"  Trust near CTA detected in {len(psy['trust_near_cta_files'])} file(s).")
    if psy["craft_signals"]:
        print("  Modern typography & UX craft tokens:")
        for name, count in psy["craft_signals"].items():
            print(f"    {name:<26} {count:>4}")

    # Performance signals
    perf = report["performance_signals"]
    print(f"\n{sep}")
    print("PERFORMANCE SIGNALS")
    print(sep)
    print(f"  Uses next/image:                        {'YES' if perf['uses_next_image'] else 'NO'} ({perf['next_image_count']} usage(s))")
    print(f"  Priority hero image markers:            {'YES' if perf['has_priority_images'] else 'NO'}")
    print(f"  Lazy loading on below-fold media:       {'YES' if perf['has_lazy_loading'] else 'NO'}")
    print(f"  Uses next/font:                         {'YES' if perf['uses_next_font'] else 'NO'}")
    if perf["raw_img_files"]:
        print("  Raw <img> tags (prefer next/image for LCP/CLS):")
        for path in perf["raw_img_files"]:
            print(f"    {path}")
    if perf["cdn_font_files"]:
        print("  External font CDN links (prefer next/font):")
        for path in perf["cdn_font_files"]:
            print(f"    {path}")

    present_signals = {k: v for k, v in report["signals"].items() if v}
    print(f"\n{sep}")
    print("PRODUCT SIGNALS")
    print(sep)
    if present_signals:
        for name, count in present_signals.items():
            print(f"  {name:<28} {count:>4}")
    else:
        print("  None detected -- this may not be a client-facing surface.")

    present_conversion = {k: v for k, v in report["conversion_surfaces"].items() if v}
    if present_conversion:
        print(f"\n{sep}")
        print("CONVERSION SURFACES")
        print(sep)
        for name, count in present_conversion.items():
            print(f"  {name:<28} {count:>4}")

    if report["radii"]:
        print(f"\n{sep}")
        print("RADIUS USAGE")
        print(sep)
        for value, count in report["radii"]:
            excessive = EXCESSIVE_RADIUS_RE.search(value)
            flag = "  <- check: excessive for rectangular content" if excessive else ""
            print(f"  {value:<30} {count:>4}{flag}")

    if report["colors"]:
        print(f"\n{sep}")
        print("COMMON RAW COLORS  (prefer semantic tokens)")
        print(sep)
        for value, count in report["colors"]:
            print(f"  {value:<14} {count:>4}")

    if report["top_ui_files"]:
        print(f"\n{sep}")
        print("START BY READING THESE FILES")
        print(sep)
        for item in report["top_ui_files"][:8]:
            print(f"  {item['path']}  (score {item['score']})")

    for label, key in (
        ("BACKGROUND IMAGE FILES  -- verify overlay contrast (WCAG AA)", "background_image_files"),
        ("TRUST SIGNAL FILES  -- verify real content, not placeholder logos/quotes", "trust_files"),
        ("AUTH FILES  -- check labels, error copy, mobile layout, and SSO", "auth_files"),
        ("PRICING FILES  -- check tier clarity, CTA copy, and trust lines", "pricing_files"),
        ("ONBOARDING FILES  -- check progress indicator, back/skip, completion", "onboarding_files"),
        ("ILLUSTRATION FILES  -- verify consistent style and brand color", "illustration_files"),
    ):
        items = report[key]
        if items:
            print(f"\n{sep}")
            print(label)
            print(sep)
            for path in items:
                print(f"  {path}")

    print(f"\n{sep}\n")


def main() -> int:
    parser = argparse.ArgumentParser(
        description="Scan a client-facing frontend project for product design signals, "
        "dark mode readiness, design psychology compliance, performance hygiene, and AI-slop risks.",
    )
    parser.add_argument(
        "path",
        nargs="?",
        default=".",
        help="Project or app directory to scan.",
    )
    parser.add_argument(
        "--max-files",
        type=int,
        default=2500,
        help="Maximum UI files to scan (default: 2500).",
    )
    parser.add_argument(
        "--json",
        action="store_true",
        help="Print JSON output instead of a text report.",
    )
    args = parser.parse_args()

    root = Path(args.path)
    if not root.exists():
        print(f"Error: path '{root}' does not exist.")
        return 1

    report = analyze(root, args.max_files)

    if args.json:
        print(json.dumps(report, indent=2))
    else:
        print_report(report)

    return 0


if __name__ == "__main__":
    raise SystemExit(main())
