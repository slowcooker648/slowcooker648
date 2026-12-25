#!/usr/bin/env python3
"""Generate dark & light editorial bento SVG assets for slowcooker648's GitHub profile."""

from __future__ import annotations

import html
from pathlib import Path

ASSETS_DIR = Path(__file__).resolve().parent.parent / "assets"

SANS = "-apple-system, BlinkMacSystemFont, 'Segoe UI', Helvetica, Arial, sans-serif"
MONO = "ui-monospace, SFMono-Regular, 'SF Mono', Menlo, Consolas, 'Liberation Mono', monospace"

THEMES = {
    "dark": {
        "bg": "#0d1117",
        "surface": "#121720",
        "surface_elev": "#171d28",
        "border": "#262e3a",
        "border_subtle": "#202733",
        "rule": "#222935",
        "dot_grid": "#2a3342",
        "dot_opacity": "0.42",
        "ink": "#f0f3f6",
        "ink_sec": "#9aa4b2",
        "ink_muted": "#6e7887",
        "pill_bg": "#1b2230",
        "pill_border": "#2a3444",
        "pill_ink": "#b8c1ce",
        "ember": "#e57452",
        "ember_bg": "#2b1b18",
        "ember_border": "#573026",
        "steel": "#6ca8f7",
        "steel_bg": "#162337",
        "steel_border": "#2b4973",
        "sage": "#4bc08b",
        "sage_bg": "#132922",
        "sage_border": "#245443",
        "rose": "#e582a2",
        "rose_bg": "#2b1a23",
        "rose_border": "#593044",
        "amber": "#e2ad52",
        "amber_bg": "#2a2315",
        "amber_border": "#544323",
        "glow_opacity": "0.11",
    },
    "light": {
        "bg": "#ffffff",
        "surface": "#f7f9fb",
        "surface_elev": "#ffffff",
        "border": "#d6dde6",
        "border_subtle": "#e2e7ee",
        "rule": "#e3e8ef",
        "dot_grid": "#c3ccd8",
        "dot_opacity": "0.52",
        "ink": "#181d24",
        "ink_sec": "#4d5764",
        "ink_muted": "#6d7785",
        "pill_bg": "#eef2f6",
        "pill_border": "#d4dce6",
        "pill_ink": "#38424f",
        "ember": "#c44d2d",
        "ember_bg": "#fceee9",
        "ember_border": "#ecc2b5",
        "steel": "#235fb8",
        "steel_bg": "#eaf2fd",
        "steel_border": "#bdd4f5",
        "sage": "#1a7a52",
        "sage_bg": "#e7f6ee",
        "sage_border": "#b5dfc9",
        "rose": "#b54268",
        "rose_bg": "#fbecf2",
        "rose_border": "#eabfd0",
        "amber": "#9f6b10",
        "amber_bg": "#fbf3e3",
        "amber_border": "#e8d1a0",
        "glow_opacity": "0.08",
    },
}


def esc(text: str) -> str:
    return html.escape(text, quote=True)


def pill_width(label: str, font_size: float = 10.5, pad_x: float = 10, icon_w: float = 0) -> float:
    char_w = font_size * 0.61
    extra = (icon_w + 5) if icon_w else 0
    return round(len(label) * char_w + pad_x * 2 + extra, 1)


def pill(
    x: float,
    y: float,
    label: str,
    t: dict[str, str],
    tone: str = "neutral",
    height: float = 24,
    font_size: float = 10.5,
    pad_x: float = 10,
    icon_svg: str = "",
    icon_w: float = 0,
) -> tuple[str, float]:
    """Render a crisp centered monospace pill and return (svg_markup, width)."""
    w = pill_width(label, font_size=font_size, pad_x=pad_x, icon_w=icon_w)

    if tone == "neutral":
        bg, brd, fg = t["pill_bg"], t["pill_border"], t["pill_ink"]
    else:
        bg, brd, fg = t[f"{tone}_bg"], t[f"{tone}_border"], t[tone]

    ty = round(y + height * 0.5 + font_size * 0.34, 1)
    parts = [
        f'<rect x="{x}" y="{y}" width="{w}" height="{height}" rx="6" '
        f'fill="{bg}" stroke="{brd}" stroke-width="1"/>'
    ]
    if icon_svg:
        tx = round(x + pad_x + icon_w + 5, 1)
        parts.append(icon_svg)
        parts.append(
            f'<text x="{tx}" y="{ty}" font-family="{MONO}" font-size="{font_size}" '
            f'font-weight="500" fill="{fg}">{esc(label)}</text>'
        )
    else:
        cx = round(x + w * 0.5, 1)
        parts.append(
            f'<text x="{cx}" y="{ty}" text-anchor="middle" font-family="{MONO}" '
            f'font-size="{font_size}" font-weight="500" fill="{fg}">{esc(label)}</text>'
        )
    return "\n  ".join(parts), w


def pill_row(
    x: float,
    y: float,
    items: list[tuple[str, str]],
    t: dict[str, str],
    gap: float = 7,
    height: float = 24,
    font_size: float = 10.5,
    pad_x: float = 9.5,
) -> str:
    """Render a horizontal sequence of pills."""
    cur_x = x
    out: list[str] = []
    for label, tone in items:
        markup, w = pill(cur_x, y, label, t, tone=tone, height=height, font_size=font_size, pad_x=pad_x)
        out.append(markup)
        cur_x = round(cur_x + w + gap, 1)
    return "\n  ".join(out)


def render_hero(theme_name: str, t: dict[str, str]) -> str:
    w, h = 880, 224
    p = f"hero-{theme_name}"

    pills = pill_row(
        28,
        175,
        [
            ("Rust & C#", "ember"),
            ("Python & TS", "neutral"),
            ("Agent Harnesses", "neutral"),
            ("RE / Security", "neutral"),
            ("UI Craft", "neutral"),
        ],
        t,
        gap=7,
        height=24,
        font_size=10.5,
    )

    return f'''<svg xmlns="http://www.w3.org/2000/svg" width="{w}" height="{h}" viewBox="0 0 {w} {h}" role="img" aria-label="slowcooker648 GitHub Profile Header">
  <defs>
    <clipPath id="{p}-clip">
      <rect x="0.5" y="0.5" width="{w - 1}" height="{h - 1}" rx="16"/>
    </clipPath>
    <pattern id="{p}-dots" width="22" height="22" patternUnits="userSpaceOnUse">
      <circle cx="1.5" cy="1.5" r="1" fill="{t["dot_grid"]}" opacity="{t["dot_opacity"]}"/>
    </pattern>
    <radialGradient id="{p}-glow" cx="84%" cy="18%" r="58%">
      <stop offset="0%" stop-color="{t["ember"]}" stop-opacity="{t["glow_opacity"]}"/>
      <stop offset="100%" stop-color="{t["ember"]}" stop-opacity="0"/>
    </radialGradient>
    <linearGradient id="{p}-sweep" x1="0%" y1="0%" x2="100%" y2="100%">
      <stop offset="0%" stop-color="{t["sage"]}" stop-opacity="0.35"/>
      <stop offset="100%" stop-color="{t["sage"]}" stop-opacity="0"/>
    </linearGradient>
    <style>
      @keyframes {p}-pulse {{
        0%, 100% {{ opacity: 0.9; transform: scale(1); }}
        50% {{ opacity: 0.2; transform: scale(1.65); }}
      }}
      @keyframes {p}-radar {{
        from {{ transform: rotate(0deg); }}
        to {{ transform: rotate(360deg); }}
      }}
      .{p}-ring {{
        transform-box: fill-box;
        transform-origin: center;
        animation: {p}-pulse 3.2s ease-in-out infinite;
      }}
      .{p}-scan {{
        transform-origin: 794px 130px;
        animation: {p}-radar 11s linear infinite;
      }}
      @media (prefers-reduced-motion: reduce) {{
        .{p}-ring, .{p}-scan {{ animation: none; }}
      }}
    </style>
  </defs>

  <g clip-path="url(#{p}-clip)">
    <rect x="0.5" y="0.5" width="{w - 1}" height="{h - 1}" rx="16" fill="{t["surface"]}"/>
    <rect x="0" y="0" width="{w}" height="{h}" fill="url(#{p}-dots)"/>
    <rect x="0" y="0" width="{w}" height="{h}" fill="url(#{p}-glow)"/>
    <rect x="28" y="0.5" width="76" height="2.5" fill="{t["ember"]}"/>
  </g>
  <rect x="0.5" y="0.5" width="{w - 1}" height="{h - 1}" rx="16" fill="none" stroke="{t["border"]}" stroke-width="1"/>

  <!-- Top utility header -->
  <circle cx="33" cy="25" r="5.5" fill="{t["sage"]}" opacity="0.24" class="{p}-ring"/>
  <circle cx="33" cy="25" r="3" fill="{t["sage"]}"/>
  <text x="46" y="29" font-family="{MONO}" font-size="10.5" font-weight="600" letter-spacing="1.1" fill="{t["ink_muted"]}">SLOWCOOKER648  //  INDEX</text>
  <text x="852" y="29" text-anchor="end" font-family="{MONO}" font-size="10.5" letter-spacing="0.7" fill="{t["ink_muted"]}">EST. 2017  ·  LOCAL-FIRST SYSTEMS &amp; AGENTIC LAB</text>
  <line x1="28" y1="44" x2="852" y2="44" stroke="{t["rule"]}" stroke-width="1"/>

  <!-- Main display title & lead -->
  <text x="28" y="96" font-family="{SANS}" font-size="38" font-weight="700" letter-spacing="-1.1" fill="{t["ink"]}">slowcooker648<tspan fill="{t["ember"]}">.</tspan></text>
  <text x="28" y="128" font-family="{SANS}" font-size="14" font-weight="400" fill="{t["ink_sec"]}">Building local-first native utilities, multi-agent QA loops, and ML deal radars.</text>
  <text x="28" y="150" font-family="{SANS}" font-size="14" font-weight="400" fill="{t["ink_sec"]}">Drawn to low-level systems, reverse engineering, and interfaces with real craft.</text>

  <!-- Bottom craft pills -->
  {pills}

  <!-- Right architectural instrument panel (bottom aligned flush with pills at y=199) -->
  <rect x="606" y="61" width="246" height="138" rx="12" fill="{t["surface_elev"]}" stroke="{t["border_subtle"]}" stroke-width="1"/>

  <!-- Telemetry rows (left half of inset) -->
  <text x="622" y="83" font-family="{MONO}" font-size="9.5" letter-spacing="0.9" fill="{t["ink_muted"]}">BUILD</text>
  <text x="622" y="99" font-family="{SANS}" font-size="12.5" font-weight="600" fill="{t["ink"]}">Local-first</text>

  <line x1="622" y1="109" x2="722" y2="109" stroke="{t["rule"]}" stroke-width="1"/>
  <text x="622" y="125" font-family="{MONO}" font-size="9.5" letter-spacing="0.9" fill="{t["ink_muted"]}">STACK</text>
  <text x="622" y="141" font-family="{SANS}" font-size="12.5" font-weight="600" fill="{t["ink"]}">Native + AI</text>

  <line x1="622" y1="151" x2="722" y2="151" stroke="{t["rule"]}" stroke-width="1"/>
  <text x="622" y="167" font-family="{MONO}" font-size="9.5" letter-spacing="0.9" fill="{t["ink_muted"]}">STANDARD</text>
  <text x="622" y="183" font-family="{SANS}" font-size="12.5" font-weight="600" fill="{t["ember"]}">Craft &gt; Slop</text>

  <!-- Minimal geometric radar emblem (right half of inset) -->
  <line x1="734" y1="74" x2="734" y2="186" stroke="{t["rule"]}" stroke-width="1"/>
  <circle cx="794" cy="130" r="43" fill="none" stroke="{t["border"]}" stroke-width="1" stroke-dasharray="2.5 3.5"/>
  <circle cx="794" cy="130" r="28" fill="none" stroke="{t["rule"]}" stroke-width="1"/>
  <circle cx="794" cy="130" r="14" fill="none" stroke="{t["rule"]}" stroke-width="1"/>
  <line x1="747" y1="130" x2="841" y2="130" stroke="{t["rule"]}" stroke-width="1"/>
  <line x1="794" y1="83" x2="794" y2="177" stroke="{t["rule"]}" stroke-width="1"/>
  <g class="{p}-scan">
    <path d="M794,130 L794,87 A43,43 0 0,1 833,112 Z" fill="url(#{p}-sweep)"/>
    <line x1="794" y1="130" x2="794" y2="87" stroke="{t["sage"]}" stroke-width="1.2" opacity="0.75"/>
  </g>
  <circle cx="814" cy="110" r="2.6" fill="{t["ember"]}"/>
  <circle cx="775" cy="145" r="2.4" fill="{t["steel"]}"/>
  <circle cx="817" cy="146" r="2.2" fill="{t["rose"]}"/>
  <circle cx="794" cy="130" r="2.8" fill="{t["sage"]}"/>
</svg>
'''


def render_project_hotspot(theme_name: str, t: dict[str, str]) -> str:
    w, h = 880, 262
    oy = 28  # vertical offset below section eyebrow
    p = f"hotspot-{theme_name}"

    ver_pill, ver_w = pill(204, oy + 18, "v1.3.9", t, tone="steel", height=21, font_size=10, pad_x=8)
    mit_pill, _ = pill(round(204 + ver_w + 6, 1), oy + 18, "MIT", t, tone="neutral", height=21, font_size=10, pad_x=8)

    stack_pills = pill_row(
        28,
        oy + 180,
        [
            ("C# / .NET 4.8", "steel"),
            ("Rust Core", "ember"),
            ("Swift", "neutral"),
            ("C", "neutral"),
            ("PowerShell", "neutral"),
        ],
        t,
        gap=7,
        height=24,
        font_size=10.5,
    )

    return f'''<svg xmlns="http://www.w3.org/2000/svg" width="{w}" height="{h}" viewBox="0 0 {w} {h}" role="img" aria-label="Selected Works — 01 OneClickHotspot Public Repository Showcase">
  <defs>
    <clipPath id="{p}-clip">
      <rect x="0.5" y="{oy + 0.5}" width="{w - 1}" height="233" rx="16"/>
    </clipPath>
    <radialGradient id="{p}-glow" cx="12%" cy="10%" r="55%">
      <stop offset="0%" stop-color="{t["steel"]}" stop-opacity="{t["glow_opacity"]}"/>
      <stop offset="100%" stop-color="{t["steel"]}" stop-opacity="0"/>
    </radialGradient>
  </defs>

  <!-- Section header -->
  <text x="2" y="14" font-family="{MONO}" font-size="10.5" font-weight="600" letter-spacing="1.1" fill="{t["ink_muted"]}">SELECTED WORKS  //  01–03</text>
  <line x1="202" y1="10.5" x2="879" y2="10.5" stroke="{t["rule"]}" stroke-width="1"/>

  <g clip-path="url(#{p}-clip)">
    <rect x="0.5" y="{oy + 0.5}" width="{w - 1}" height="233" rx="16" fill="{t["surface"]}"/>
    <rect x="0" y="{oy}" width="{w}" height="234" fill="url(#{p}-glow)"/>
    <rect x="28" y="{oy + 0.5}" width="76" height="2.5" fill="{t["steel"]}"/>
  </g>
  <rect x="0.5" y="{oy + 0.5}" width="{w - 1}" height="233" rx="16" fill="none" stroke="{t["border"]}" stroke-width="1"/>

  <!-- Eyebrow bar -->
  <text x="28" y="{oy + 32}" font-family="{MONO}" font-size="10.5" font-weight="700" fill="{t["steel"]}">01</text>
  <text x="48" y="{oy + 32}" font-family="{MONO}" font-size="10.5" letter-spacing="0.8" fill="{t["ink_muted"]}">·  PUBLIC REPOSITORY</text>
  {ver_pill}
  {mit_pill}
  <text x="852" y="{oy + 32}" text-anchor="end" font-family="{MONO}" font-size="11" font-weight="500" fill="{t["steel"]}">slowcooker648/OneClickHotspot  ↗</text>
  <line x1="28" y1="{oy + 48}" x2="852" y2="{oy + 48}" stroke="{t["rule"]}" stroke-width="1"/>

  <!-- Left column -->
  <text x="28" y="{oy + 84}" font-family="{SANS}" font-size="25" font-weight="700" letter-spacing="-0.6" fill="{t["ink"]}">OneClickHotspot</text>
  <text x="28" y="{oy + 112}" font-family="{SANS}" font-size="13.5" fill="{t["ink_sec"]}">Free, portable one-click Windows mobile hotspot with built-in</text>
  <text x="28" y="{oy + 133}" font-family="{SANS}" font-size="13.5" fill="{t["ink_sec"]}">diagnostics and self-healing fixes. Zero installers, accounts, or</text>
  <text x="28" y="{oy + 154}" font-family="{SANS}" font-size="13.5" fill="{t["ink_sec"]}">telemetry — backed by SHA-256 verification and build provenance.</text>

  {stack_pills}

  <!-- Right architecture card -->
  <rect x="540" y="{oy + 64}" width="312" height="146" rx="12" fill="{t["surface_elev"]}" stroke="{t["border_subtle"]}" stroke-width="1"/>
  <circle cx="556" cy="{oy + 83}" r="3" fill="{t["steel"]}"/>
  <text x="566" y="{oy + 86.5}" font-family="{MONO}" font-size="10" font-weight="600" letter-spacing="0.8" fill="{t["ink_muted"]}">HOTSPOT-CORE  //  TARGETS</text>
  <line x1="554" y1="{oy + 97}" x2="838" y2="{oy + 97}" stroke="{t["rule"]}" stroke-width="1"/>

  <!-- Platform rows -->
  <circle cx="560" cy="{oy + 118}" r="3.2" fill="{t["sage"]}"/>
  <text x="572" y="{oy + 122}" font-family="{SANS}" font-size="12.5" font-weight="600" fill="{t["ink"]}">Windows</text>
  <text x="640" y="{oy + 122}" font-family="{SANS}" font-size="11.5" fill="{t["ink_muted"]}">C# tray + diagnostics</text>
  <text x="836" y="{oy + 122}" text-anchor="end" font-family="{MONO}" font-size="10" font-weight="600" fill="{t["sage"]}">RELEASED</text>

  <circle cx="560" cy="{oy + 144}" r="3.2" fill="{t["ember"]}"/>
  <text x="572" y="{oy + 148}" font-family="{SANS}" font-size="12.5" font-weight="600" fill="{t["ink"]}">macOS</text>
  <text x="640" y="{oy + 148}" font-family="{SANS}" font-size="11.5" fill="{t["ink_muted"]}">Swift + Rust core</text>
  <text x="836" y="{oy + 148}" text-anchor="end" font-family="{MONO}" font-size="10" font-weight="600" fill="{t["ember"]}">IN TREE</text>

  <circle cx="560" cy="{oy + 170}" r="3.2" fill="{t["ember"]}"/>
  <text x="572" y="{oy + 174}" font-family="{SANS}" font-size="12.5" font-weight="600" fill="{t["ink"]}">Linux</text>
  <text x="640" y="{oy + 174}" font-family="{SANS}" font-size="11.5" fill="{t["ink_muted"]}">C / Rust native port</text>
  <text x="836" y="{oy + 174}" text-anchor="end" font-family="{MONO}" font-size="10" font-weight="600" fill="{t["ember"]}">IN TREE</text>

  <line x1="554" y1="{oy + 185}" x2="838" y2="{oy + 185}" stroke="{t["rule"]}" stroke-width="1"/>
  <!-- Crisp vector check icon -->
  <path d="M556 {oy + 198.5} l2.5 2.5 4.8 -5.2" fill="none" stroke="{t["sage"]}" stroke-width="1.4" stroke-linecap="round" stroke-linejoin="round"/>
  <text x="569" y="{oy + 201}" font-family="{MONO}" font-size="10" fill="{t["ink_muted"]}">SHA-256 checksums + gh attestation verify</text>
</svg>
'''


def render_projects_bento(theme_name: str, t: dict[str, str]) -> str:
    w, h = 880, 290
    p = f"bento-{theme_name}"

    priv_w = pill_width("PRIVATE", font_size=9.5, pad_x=8, icon_w=9)
    priv_x = round(408 - priv_w, 1)
    lock_icon = (
        f'<g transform="translate({round(priv_x + 8, 1)}, 22.5)" fill="none" stroke="{t["rose"]}" stroke-width="1.25" stroke-linecap="round">'
        f'<rect x="1" y="5" width="7" height="5.2" rx="1.2"/>'
        f'<path d="M2.5 5V3.3a2 2 0 0 1 4 0V5"/>'
        f'</g>'
    )
    priv_pill, _ = pill(priv_x, 18, "PRIVATE", t, tone="rose", height=21, font_size=9.5, pad_x=8, icon_svg=lock_icon, icon_w=9)

    lab_w = pill_width("R&D LAB", font_size=9.5, pad_x=9)
    lab_x = round(856 - lab_w, 1)
    lab_pill, _ = pill(lab_x, 18, "R&D LAB", t, tone="sage", height=21, font_size=9.5, pad_x=9)

    left_pills = pill_row(
        24,
        244,
        [
            ("Python", "rose"),
            ("PySide6", "neutral"),
            ("Next.js 15", "neutral"),
            ("TypeScript", "neutral"),
            ("ML / OCR", "neutral"),
        ],
        t,
        gap=6,
        height=23,
        font_size=10,
        pad_x=8.5,
    )

    right_pills = pill_row(
        472,
        244,
        [
            ("Agents", "sage"),
            ("QA Loop", "neutral"),
            ("Hollowroot Clash", "neutral"),
            ("Spore Knight Arena", "neutral"),
        ],
        t,
        gap=6,
        height=23,
        font_size=10,
        pad_x=8.5,
    )

    jirai_bullets = [
        "Watches Depop, Vinted, Poshmark & eBay (33 brands)",
        "Huber-IRLS pricing, AppealMLP & OpenCLIP/OCR",
        "PySide6 desktop + Next.js 15 shared-taste web UI",
        "Discord alerts with Watch, Pass & label checks",
    ]
    qa_bullets = [
        "Targets Hollowroot Clash & Spore Knight Arena",
        "Controller dispatches parallel browser QA agents",
        "Audits gameplay, frame hitches & 360–1440px UI",
        "Merges real playtests into ranked fix rounds",
    ]

    def bullet_lines(x_dot: float, y_start: float, lines: list[str], dot_color: str) -> str:
        out: list[str] = []
        for idx, text in enumerate(lines):
            y = y_start + idx * 25
            out.append(f'<circle cx="{x_dot}" cy="{y - 4}" r="2.2" fill="{dot_color}"/>')
            out.append(
                f'<text x="{x_dot + 12}" y="{y}" font-family="{SANS}" font-size="12.5" '
                f'fill="{t["ink_sec"]}">{esc(text)}</text>'
            )
        return "\n  ".join(out)

    left_list = bullet_lines(28, 142, jirai_bullets, t["rose"])
    right_list = bullet_lines(476, 142, qa_bullets, t["sage"])

    return f'''<svg xmlns="http://www.w3.org/2000/svg" width="{w}" height="{h}" viewBox="0 0 {w} {h}" role="img" aria-label="JiraiRadar and Pillowfort Autonomous QA Loop">
  <defs>
    <clipPath id="{p}-clip-l">
      <rect x="0.5" y="0.5" width="431" height="{h - 1}" rx="16"/>
    </clipPath>
    <clipPath id="{p}-clip-r">
      <rect x="448.5" y="0.5" width="431" height="{h - 1}" rx="16"/>
    </clipPath>
    <radialGradient id="{p}-glow-l" cx="14%" cy="0%" r="65%">
      <stop offset="0%" stop-color="{t["rose"]}" stop-opacity="{t["glow_opacity"]}"/>
      <stop offset="100%" stop-color="{t["rose"]}" stop-opacity="0"/>
    </radialGradient>
    <radialGradient id="{p}-glow-r" cx="14%" cy="0%" r="65%">
      <stop offset="0%" stop-color="{t["sage"]}" stop-opacity="{t["glow_opacity"]}"/>
      <stop offset="100%" stop-color="{t["sage"]}" stop-opacity="0"/>
    </radialGradient>
  </defs>

  <!-- Left Card: 02 JiraiRadar -->
  <g clip-path="url(#{p}-clip-l)">
    <rect x="0.5" y="0.5" width="431" height="{h - 1}" rx="16" fill="{t["surface"]}"/>
    <rect x="0.5" y="0.5" width="431" height="{h - 1}" fill="url(#{p}-glow-l)"/>
    <rect x="24" y="0.5" width="60" height="2.5" fill="{t["rose"]}"/>
  </g>
  <rect x="0.5" y="0.5" width="431" height="{h - 1}" rx="16" fill="none" stroke="{t["border"]}" stroke-width="1"/>

  <text x="24" y="32" font-family="{MONO}" font-size="10.5" font-weight="700" fill="{t["rose"]}">02</text>
  <text x="44" y="32" font-family="{MONO}" font-size="10.5" letter-spacing="0.8" fill="{t["ink_muted"]}">·  CURATION &amp; DEAL RADAR</text>
  {priv_pill}
  <line x1="24" y1="48" x2="408" y2="48" stroke="{t["rule"]}" stroke-width="1"/>

  <text x="24" y="82" font-family="{SANS}" font-size="22" font-weight="700" letter-spacing="-0.5" fill="{t["ink"]}">JiraiRadar</text>
  <text x="24" y="104" font-family="{SANS}" font-size="13" fill="{t["ink_muted"]}">Local-first J-fashion deal radar &amp; shared taste ML</text>
  <line x1="24" y1="118" x2="408" y2="118" stroke="{t["rule"]}" stroke-width="1"/>

  {left_list}
  {left_pills}

  <!-- Right Card: 03 Autonomous QA Loop -->
  <g clip-path="url(#{p}-clip-r)">
    <rect x="448.5" y="0.5" width="431" height="{h - 1}" rx="16" fill="{t["surface"]}"/>
    <rect x="448.5" y="0.5" width="431" height="{h - 1}" fill="url(#{p}-glow-r)"/>
    <rect x="472" y="0.5" width="60" height="2.5" fill="{t["sage"]}"/>
  </g>
  <rect x="448.5" y="0.5" width="431" height="{h - 1}" rx="16" fill="none" stroke="{t["border"]}" stroke-width="1"/>

  <text x="472" y="32" font-family="{MONO}" font-size="10.5" font-weight="700" fill="{t["sage"]}">03</text>
  <text x="492" y="32" font-family="{MONO}" font-size="10.5" letter-spacing="0.8" fill="{t["ink_muted"]}">·  AGENTIC QA HARNESS</text>
  {lab_pill}
  <line x1="472" y1="48" x2="856" y2="48" stroke="{t["rule"]}" stroke-width="1"/>

  <text x="472" y="82" font-family="{SANS}" font-size="22" font-weight="700" letter-spacing="-0.5" fill="{t["ink"]}">Pillowfort QA Loop</text>
  <text x="472" y="104" font-family="{SANS}" font-size="13" fill="{t["ink_muted"]}">Autonomous build, playtest &amp; regression loop</text>
  <line x1="472" y1="118" x2="856" y2="118" stroke="{t["rule"]}" stroke-width="1"/>

  {right_list}
  {right_pills}
</svg>
'''


def render_interests(theme_name: str, t: dict[str, str]) -> str:
    w, h = 880, 336
    p = f"int-{theme_name}"

    t1_pills = pill_row(24, 126, [("MCP", "ember"), ("Orchestration", "neutral"), ("Context Tooling", "neutral"), ("Skills", "neutral")], t, gap=6, height=22, font_size=10, pad_x=8)
    t2_pills = pill_row(472, 126, [("Rust", "steel"), ("Windows", "neutral"), ("Native UI", "neutral"), ("Zero Bloat", "neutral")], t, gap=6, height=22, font_size=10, pad_x=8)

    t3_pills = pill_row(20, 294, [("Ghidra", "amber"), ("AppSec", "neutral"), ("OSINT", "neutral")], t, gap=6, height=22, font_size=10, pad_x=8)
    t4_pills = pill_row(319, 294, [("Motion", "rose"), ("Design", "neutral"), ("WebGPU", "neutral")], t, gap=6, height=22, font_size=10, pad_x=8)
    t5_pills = pill_row(618, 294, [("Game Loops", "sage"), ("RL", "neutral"), ("Curation", "neutral")], t, gap=6, height=22, font_size=10, pad_x=8)

    return f'''<svg xmlns="http://www.w3.org/2000/svg" width="{w}" height="{h}" viewBox="0 0 {w} {h}" role="img" aria-label="Focus Areas and Technical Interests">
  <defs>
    <clipPath id="{p}-c1"><rect x="0.5" y="28.5" width="431" height="135" rx="14"/></clipPath>
    <clipPath id="{p}-c2"><rect x="448.5" y="28.5" width="431" height="135" rx="14"/></clipPath>
    <clipPath id="{p}-c3"><rect x="0.5" y="179.5" width="281" height="155" rx="14"/></clipPath>
    <clipPath id="{p}-c4"><rect x="299.5" y="179.5" width="281" height="155" rx="14"/></clipPath>
    <clipPath id="{p}-c5"><rect x="598.5" y="179.5" width="281" height="155" rx="14"/></clipPath>
  </defs>

  <!-- Section header -->
  <text x="2" y="14" font-family="{MONO}" font-size="10.5" font-weight="600" letter-spacing="1.1" fill="{t["ink_muted"]}">FOCUS &amp; INTERESTS  //  FIVE DOMAINS</text>
  <line x1="274" y1="10.5" x2="879" y2="10.5" stroke="{t["rule"]}" stroke-width="1"/>

  <!-- ROW 1, TILE 1: AI Agents & Harnesses -->
  <g clip-path="url(#{p}-c1)">
    <rect x="0.5" y="28.5" width="431" height="135" rx="14" fill="{t["surface"]}"/>
    <rect x="24" y="28.5" width="44" height="2" fill="{t["ember"]}"/>
  </g>
  <rect x="0.5" y="28.5" width="431" height="135" rx="14" fill="none" stroke="{t["border"]}" stroke-width="1"/>
  <rect x="24" y="45" width="26" height="26" rx="7" fill="{t["ember_bg"]}" stroke="{t["ember_border"]}" stroke-width="1"/>
  <g stroke="{t["ember"]}" stroke-width="1.4" fill="none" stroke-linecap="round">
    <line x1="33" y1="58" x2="41" y2="53"/>
    <line x1="33" y1="58" x2="41" y2="63"/>
    <circle cx="32" cy="58" r="2" fill="{t["ember"]}"/>
    <circle cx="42" cy="53" r="1.8" fill="{t["ember"]}"/>
    <circle cx="42" cy="63" r="1.8" fill="{t["ember"]}"/>
  </g>
  <text x="60" y="63" font-family="{SANS}" font-size="15.5" font-weight="700" fill="{t["ink"]}">AI Agents &amp; Harnesses</text>
  <text x="408" y="62" text-anchor="end" font-family="{MONO}" font-size="10" fill="{t["ink_muted"]}">01</text>
  <text x="24" y="92" font-family="{SANS}" font-size="12.5" fill="{t["ink_sec"]}">Multi-agent orchestration, MCP servers, context</text>
  <text x="24" y="110" font-family="{SANS}" font-size="12.5" fill="{t["ink_sec"]}">compression, and token-lean coding agent workflows.</text>
  {t1_pills}

  <!-- ROW 1, TILE 2: Native Desktop & Systems -->
  <g clip-path="url(#{p}-c2)">
    <rect x="448.5" y="28.5" width="431" height="135" rx="14" fill="{t["surface"]}"/>
    <rect x="472" y="28.5" width="44" height="2" fill="{t["steel"]}"/>
  </g>
  <rect x="448.5" y="28.5" width="431" height="135" rx="14" fill="none" stroke="{t["border"]}" stroke-width="1"/>
  <rect x="472" y="45" width="26" height="26" rx="7" fill="{t["steel_bg"]}" stroke="{t["steel_border"]}" stroke-width="1"/>
  <g stroke="{t["steel"]}" stroke-width="1.35" fill="none" stroke-linecap="round" stroke-linejoin="round">
    <rect x="478" y="51.5" width="14" height="13" rx="2"/>
    <path d="M481.5 56l2.5 2-2.5 2"/>
    <line x1="486" y1="60.5" x2="489.5" y2="60.5"/>
  </g>
  <text x="508" y="63" font-family="{SANS}" font-size="15.5" font-weight="700" fill="{t["ink"]}">Native Desktop &amp; Systems</text>
  <text x="856" y="62" text-anchor="end" font-family="{MONO}" font-size="10" fill="{t["ink_muted"]}">02</text>
  <text x="472" y="92" font-family="{SANS}" font-size="12.5" fill="{t["ink_sec"]}">Fast, portable utilities in Rust, C#, Swift &amp; C —</text>
  <text x="472" y="110" font-family="{SANS}" font-size="12.5" fill="{t["ink_sec"]}">Windows internals, GPUI/egui apps, and zero bloat.</text>
  {t2_pills}

  <!-- ROW 2, TILE 3: Security, RE & OSINT -->
  <g clip-path="url(#{p}-c3)">
    <rect x="0.5" y="179.5" width="281" height="155" rx="14" fill="{t["surface"]}"/>
    <rect x="20" y="179.5" width="40" height="2" fill="{t["amber"]}"/>
  </g>
  <rect x="0.5" y="179.5" width="281" height="155" rx="14" fill="none" stroke="{t["border"]}" stroke-width="1"/>
  <rect x="20" y="196" width="24" height="24" rx="6" fill="{t["amber_bg"]}" stroke="{t["amber_border"]}" stroke-width="1"/>
  <path d="M32 201.5l5.5 2.2v4.3c0 3.3-2.3 5.8-5.5 7-3.2-1.2-5.5-3.7-5.5-7v-4.3z" fill="none" stroke="{t["amber"]}" stroke-width="1.35" stroke-linejoin="round"/>
  <text x="53" y="213" font-family="{SANS}" font-size="14.5" font-weight="700" fill="{t["ink"]}">Security, RE &amp; OSINT</text>
  <text x="261" y="212" text-anchor="end" font-family="{MONO}" font-size="10" fill="{t["ink_muted"]}">03</text>
  <text x="20" y="241" font-family="{SANS}" font-size="12" fill="{t["ink_sec"]}">Binary analysis with Ghidra &amp;</text>
  <text x="20" y="259" font-family="{SANS}" font-size="12" fill="{t["ink_sec"]}">Cutter, anti-RE defense, app</text>
  <text x="20" y="277" font-family="{SANS}" font-size="12" fill="{t["ink_sec"]}">security, and OSINT recon tools.</text>
  {t3_pills}

  <!-- ROW 2, TILE 4: UI Craft & Graphics -->
  <g clip-path="url(#{p}-c4)">
    <rect x="299.5" y="179.5" width="281" height="155" rx="14" fill="{t["surface"]}"/>
    <rect x="319" y="179.5" width="40" height="2" fill="{t["rose"]}"/>
  </g>
  <rect x="299.5" y="179.5" width="281" height="155" rx="14" fill="none" stroke="{t["border"]}" stroke-width="1"/>
  <rect x="319" y="196" width="24" height="24" rx="6" fill="{t["rose_bg"]}" stroke="{t["rose_border"]}" stroke-width="1"/>
  <g fill="none" stroke="{t["rose"]}" stroke-width="1.3" stroke-linejoin="round">
    <polygon points="331,201.5 337,204.8 337,211.2 331,214.5 325,211.2 325,204.8"/>
    <polyline points="325,204.8 331,208 337,204.8"/>
    <line x1="331" y1="208" x2="331" y2="214.5"/>
  </g>
  <text x="352" y="213" font-family="{SANS}" font-size="14.5" font-weight="700" fill="{t["ink"]}">UI Craft &amp; Graphics</text>
  <text x="560" y="212" text-anchor="end" font-family="{MONO}" font-size="10" fill="{t["ink_muted"]}">04</text>
  <text x="319" y="241" font-family="{SANS}" font-size="12" fill="{t["ink_sec"]}">Anti-slop design systems, sharp</text>
  <text x="319" y="259" font-family="{SANS}" font-size="12" fill="{t["ink_sec"]}">micro-interactions, hi-bit 3D,</text>
  <text x="319" y="277" font-family="{SANS}" font-size="12" fill="{t["ink_sec"]}">WebGPU &amp; Rust GPU engines.</text>
  {t4_pills}

  <!-- ROW 2, TILE 5: Games, RL & Curation -->
  <g clip-path="url(#{p}-c5)">
    <rect x="598.5" y="179.5" width="281" height="155" rx="14" fill="{t["surface"]}"/>
    <rect x="618" y="179.5" width="40" height="2" fill="{t["sage"]}"/>
  </g>
  <rect x="598.5" y="179.5" width="281" height="155" rx="14" fill="none" stroke="{t["border"]}" stroke-width="1"/>
  <rect x="618" y="196" width="24" height="24" rx="6" fill="{t["sage_bg"]}" stroke="{t["sage_border"]}" stroke-width="1"/>
  <g fill="none" stroke="{t["sage"]}" stroke-width="1.35" stroke-linecap="round" stroke-linejoin="round">
    <rect x="623.5" y="204.5" width="13" height="8" rx="3.5"/>
    <line x1="627.5" y1="206.8" x2="627.5" y2="210.2"/>
    <line x1="625.8" y1="208.5" x2="629.2" y2="208.5"/>
    <circle cx="633.2" cy="207.7" r="0.6" fill="{t["sage"]}"/>
    <circle cx="631.6" cy="209.5" r="0.6" fill="{t["sage"]}"/>
  </g>
  <text x="651" y="213" font-family="{SANS}" font-size="14.5" font-weight="700" fill="{t["ink"]}">Games, RL &amp; Curation</text>
  <text x="859" y="212" text-anchor="end" font-family="{MONO}" font-size="10" fill="{t["ink_muted"]}">05</text>
  <text x="618" y="241" font-family="{SANS}" font-size="12" fill="{t["ink_sec"]}">Browser MOBAs, agent playtest</text>
  <text x="618" y="259" font-family="{SANS}" font-size="12" fill="{t["ink_sec"]}">loops, reinforcement learning,</text>
  <text x="618" y="277" font-family="{SANS}" font-size="12" fill="{t["ink_sec"]}">AI companions &amp; fashion radars.</text>
  {t5_pills}
</svg>
'''


def render_stack(theme_name: str, t: dict[str, str]) -> str:
    w, h = 880, 148
    p = f"stack-{theme_name}"

    return f'''<svg xmlns="http://www.w3.org/2000/svg" width="{w}" height="{h}" viewBox="0 0 {w} {h}" role="img" aria-label="Core Toolkit and Engineering Principles">
  <defs>
    <clipPath id="{p}-l"><rect x="0.5" y="0.5" width="551" height="{h - 1}" rx="14"/></clipPath>
    <clipPath id="{p}-r"><rect x="568.5" y="0.5" width="311" height="{h - 1}" rx="14"/></clipPath>
  </defs>

  <!-- Left Tile: Core Toolkit -->
  <g clip-path="url(#{p}-l)">
    <rect x="0.5" y="0.5" width="551" height="{h - 1}" rx="14" fill="{t["surface"]}"/>
  </g>
  <rect x="0.5" y="0.5" width="551" height="{h - 1}" rx="14" fill="none" stroke="{t["border"]}" stroke-width="1"/>
  <text x="24" y="28" font-family="{MONO}" font-size="10.5" font-weight="600" letter-spacing="1.0" fill="{t["ink_muted"]}">CORE TOOLKIT</text>
  <text x="528" y="28" text-anchor="end" font-family="{MONO}" font-size="10" letter-spacing="0.6" fill="{t["ink_muted"]}">LANGUAGES &amp; INFRA</text>
  <line x1="24" y1="40" x2="528" y2="40" stroke="{t["rule"]}" stroke-width="1"/>

  <text x="24" y="67" font-family="{MONO}" font-size="10.5" font-weight="700" fill="{t["ember"]}">SYSTEMS</text>
  <text x="108" y="67" font-family="{SANS}" font-size="13" fill="{t["ink"]}">Rust  ·  C# (.NET)  ·  Swift  ·  C  ·  PowerShell</text>

  <line x1="24" y1="81" x2="528" y2="81" stroke="{t["rule"]}" stroke-width="1" opacity="0.65"/>
  <text x="24" y="99" font-family="{MONO}" font-size="10.5" font-weight="700" fill="{t["steel"]}">APP &amp; ML</text>
  <text x="108" y="99" font-family="{SANS}" font-size="13" fill="{t["ink"]}">Python  ·  PySide6  ·  TypeScript  ·  Next.js  ·  OpenCLIP</text>

  <line x1="24" y1="113" x2="528" y2="113" stroke="{t["rule"]}" stroke-width="1" opacity="0.65"/>
  <text x="24" y="131" font-family="{MONO}" font-size="10.5" font-weight="700" fill="{t["sage"]}">TOOLING</text>
  <text x="108" y="131" font-family="{SANS}" font-size="13" fill="{t["ink"]}">Multi-Agent QA  ·  MCP  ·  GitHub Actions  ·  Ghidra</text>

  <!-- Right Tile: How I Build -->
  <g clip-path="url(#{p}-r)">
    <rect x="568.5" y="0.5" width="311" height="{h - 1}" rx="14" fill="{t["surface"]}"/>
  </g>
  <rect x="568.5" y="0.5" width="311" height="{h - 1}" rx="14" fill="none" stroke="{t["border"]}" stroke-width="1"/>
  <text x="590" y="28" font-family="{MONO}" font-size="10.5" font-weight="600" letter-spacing="1.0" fill="{t["ink_muted"]}">HOW I BUILD</text>
  <line x1="590" y1="40" x2="858" y2="40" stroke="{t["rule"]}" stroke-width="1"/>

  <text x="590" y="67" font-family="{MONO}" font-size="10.5" font-weight="700" fill="{t["ember"]}">01</text>
  <text x="616" y="67" font-family="{SANS}" font-size="13" fill="{t["ink"]}">Local-first, zero telemetry</text>

  <line x1="590" y1="81" x2="858" y2="81" stroke="{t["rule"]}" stroke-width="1" opacity="0.65"/>
  <text x="590" y="99" font-family="{MONO}" font-size="10.5" font-weight="700" fill="{t["steel"]}">02</text>
  <text x="616" y="99" font-family="{SANS}" font-size="13" fill="{t["ink"]}">Verify in real runs, not vibes</text>

  <line x1="590" y1="113" x2="858" y2="113" stroke="{t["rule"]}" stroke-width="1" opacity="0.65"/>
  <text x="590" y="131" font-family="{MONO}" font-size="10.5" font-weight="700" fill="{t["sage"]}">03</text>
  <text x="616" y="131" font-family="{SANS}" font-size="13" fill="{t["ink"]}">Sharp UI, minimal bloat</text>
</svg>
'''


def main() -> None:
    ASSETS_DIR.mkdir(parents=True, exist_ok=True)
    generators = {
        "hero": render_hero,
        "project-hotspot": render_project_hotspot,
        "projects-bento": render_projects_bento,
        "interests": render_interests,
        "stack": render_stack,
    }
    for name, fn in generators.items():
        for theme_name, palette in THEMES.items():
            out_path = ASSETS_DIR / f"{name}-{theme_name}.svg"
            out_path.write_text(fn(theme_name, palette), encoding="utf-8")
            print(f"Wrote {out_path.name}")


if __name__ == "__main__":
    main()
