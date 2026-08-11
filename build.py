#!/usr/bin/env python3
"""Generates the theme-paired SVG assets for the profile README.

Run `python3 build.py` after editing any copy below. Every asset is emitted twice,
once per theme, because GitHub swaps them with a <picture> element rather than
letting the SVG resolve prefers-color-scheme on its own.
"""

from pathlib import Path

OUT = Path(__file__).parent / "assets"

MONO = "ui-monospace,SFMono-Regular,'SF Mono',Menlo,Consolas,'Liberation Mono',monospace"

THEMES = {
    "dark": {
        "base": "#0B0F17",
        "grid": "#FFFFFF",
        "grid_op": "0.045",
        "panel": "#FFFFFF",
        "panel_op": "0.055",
        "stroke": "#FFFFFF",
        "stroke_op": "0.14",
        "sheen": "#FFFFFF",
        "sheen_op": "0.38",
        "text": "#E9EFF7",
        "muted": "#8C9BB0",
        "accent": "#4DB6F7",
        "accent2": "#1B8FF2",
        "pink": "#F11C6B",
        "blob_op": "0.22",
        "wedge_op": "0.24",
        "grain_op": "0.05",
        "chip_op": "0.045",
    },
    "light": {
        "base": "#E4EAF3",
        "grid": "#0F172A",
        "grid_op": "0.055",
        "panel": "#FFFFFF",
        "panel_op": "0.72",
        "stroke": "#0F172A",
        "stroke_op": "0.14",
        "sheen": "#FFFFFF",
        "sheen_op": "0.85",
        "text": "#0B1220",
        "muted": "#55627A",
        "accent": "#0F6FC4",
        "accent2": "#0066CC",
        "pink": "#C7124F",
        "blob_op": "0.15",
        "wedge_op": "0.15",
        "grain_op": "0.035",
        "chip_op": "0.42",
    },
}


def defs(t, w, h, blobs):
    """Shared filter, gradient and clip definitions plus the animated backdrop."""
    blob_markup = "".join(
        f'<ellipse class="blob b{i}" cx="{b[0]}" cy="{b[1]}" rx="{b[2]}" ry="{b[3]}" '
        f'fill="{b[4]}" opacity="{t["blob_op"]}"/>'
        for i, b in enumerate(blobs)
    )
    return f"""<defs>
  <filter id="soft" x="-60%" y="-60%" width="220%" height="220%">
    <feGaussianBlur stdDeviation="64"/>
  </filter>
  <filter id="fade" x="-30%" y="-30%" width="160%" height="160%">
    <feGaussianBlur stdDeviation="14"/>
  </filter>
  <filter id="grain" x="0" y="0" width="100%" height="100%">
    <feTurbulence type="fractalNoise" baseFrequency="0.85" numOctaves="3" stitchTiles="stitch"/>
    <feColorMatrix type="saturate" values="0"/>
  </filter>
  <linearGradient id="edge" x1="0" y1="0" x2="0" y2="1">
    <stop offset="0" stop-color="{t['sheen']}" stop-opacity="{t['sheen_op']}"/>
    <stop offset="1" stop-color="{t['sheen']}" stop-opacity="0"/>
  </linearGradient>
  <linearGradient id="sweep" x1="0" y1="0" x2="1" y2="0">
    <stop offset="0" stop-color="{t['sheen']}" stop-opacity="0"/>
    <stop offset="0.5" stop-color="{t['sheen']}" stop-opacity="0.16"/>
    <stop offset="1" stop-color="{t['sheen']}" stop-opacity="0"/>
  </linearGradient>
  <radialGradient id="wedge" gradientUnits="userSpaceOnUse" cx="1215" cy="158" r="440">
    <stop offset="0" stop-color="{t['accent']}" stop-opacity="{t['wedge_op']}"/>
    <stop offset="0.45" stop-color="{t['accent']}" stop-opacity="{float(t['wedge_op']) * 0.6:.3f}"/>
    <stop offset="1" stop-color="{t['accent']}" stop-opacity="0"/>
  </radialGradient>
  <pattern id="grid" width="34" height="34" patternUnits="userSpaceOnUse">
    <path d="M34 0H0V34" fill="none" stroke="{t['grid']}" stroke-opacity="{t['grid_op']}" stroke-width="1"/>
  </pattern>
</defs>
<rect width="{w}" height="{h}" fill="{t['base']}"/>
<g filter="url(#soft)">{blob_markup}</g>
<rect width="{w}" height="{h}" fill="url(#grid)"/>"""


def glass(x, y, w, h, r, t, cid):
    """One frosted surface: tinted fill, hairline edge, lit top edge, film grain."""
    return f"""<clipPath id="{cid}"><rect x="{x}" y="{y}" width="{w}" height="{h}" rx="{r}"/></clipPath>
<g clip-path="url(#{cid})">
  <rect x="{x}" y="{y}" width="{w}" height="{h}" fill="{t['panel']}" fill-opacity="{t['panel_op']}"/>
  <rect x="{x}" y="{y}" width="{w}" height="{h * 0.55:.0f}" fill="url(#edge)" opacity="0.10"/>
  <rect x="{x}" y="{y}" width="{w}" height="{h}" filter="url(#grain)" opacity="{t['grain_op']}"/>
  <rect class="glint" x="{x - 240}" y="{y}" width="220" height="{h}" fill="url(#sweep)"/>
</g>
<rect x="{x}" y="{y}" width="{w}" height="{h}" rx="{r}" fill="none"
      stroke="{t['stroke']}" stroke-opacity="{t['stroke_op']}" stroke-width="1"/>
<path d="M{x + r} {y + 0.5}H{x + w - r}" stroke="{t['sheen']}" stroke-opacity="{t['sheen_op']}" stroke-width="1"/>"""


HEADER_CSS = """
  .blob{animation:drift 26s ease-in-out infinite alternate}
  .b1{animation-duration:31s;animation-direction:alternate-reverse}
  @keyframes drift{from{transform:translate(0,0)}to{transform:translate(46px,-26px)}}
  .glint{animation:glint 9s cubic-bezier(.4,0,.2,1) infinite}
  @keyframes glint{0%{transform:translateX(0)}55%,100%{transform:translateX(1420px)}}
  .caret{animation:caret 1.15s steps(1) infinite}
  @keyframes caret{0%,50%{opacity:1}51%,100%{opacity:0}}
  .radar{transform-origin:1215px 158px;animation:spin 11s linear infinite}
  @keyframes spin{to{transform:rotate(360deg)}}
  .blip{animation:blip 11s ease-out infinite}
  @keyframes blip{0%,4%{opacity:.9;r:3}22%,100%{opacity:0;r:11}}
  @media (prefers-reduced-motion:reduce){*{animation:none!important}}
"""


def header(t):
    w, h = 1200, 320
    a, a2 = t["accent"], t["accent2"]
    blobs = [(250, 70, 300, 190, a), (1010, 280, 260, 170, a2)]
    return f"""<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {w} {h}" width="{w}" height="{h}" role="img" aria-label="Samuel Malkasian, founder and chief technology officer">
<style>{HEADER_CSS}</style>
{defs(t, w, h, blobs)}
{glass(28, 28, 1144, 264, 22, t, "gp")}
<g clip-path="url(#gp)">
  <g fill="none" stroke="{a}" stroke-width="1">
    <circle cx="1215" cy="158" r="120" stroke-opacity="0.20"/>
    <circle cx="1215" cy="158" r="200" stroke-opacity="0.17"/>
    <circle cx="1215" cy="158" r="280" stroke-opacity="0.14"/>
    <circle cx="1215" cy="158" r="360" stroke-opacity="0.11"/>
    <circle cx="1215" cy="158" r="440" stroke-opacity="0.08"/>
    <path d="M775 158H1215M904 -153L1215 158L904 469" stroke-opacity="0.13"/>
  </g>
  <g transform="rotate(168 1215 158)"><g class="radar">
    <path d="M1215 158L1655 158A440 440 0 0 0 1580 -88Z" fill="url(#wedge)" filter="url(#fade)"/>
    <path d="M1215 158L1655 158" stroke="{a}" stroke-opacity="0.38" stroke-width="1.2"/>
  </g></g>
  <g fill="{a}">
    <circle cx="1000" cy="100" r="2.5" opacity="0.75"/>
    <circle cx="890" cy="222" r="2.5" opacity="0.75"/>
    <circle cx="1064" cy="244" r="2.5" opacity="0.75"/>
    <circle class="blip" cx="1000" cy="100" r="3" fill="none" stroke="{a}" style="animation-delay:-2.1s"/>
    <circle class="blip" cx="890" cy="222" r="3" fill="none" stroke="{a}" style="animation-delay:-6.4s"/>
    <circle class="blip" cx="1064" cy="244" r="3" fill="none" stroke="{a}" style="animation-delay:-9.2s"/>
  </g>
</g>
<g font-family="{MONO}">
  <text x="72" y="112" font-size="52" font-weight="600" letter-spacing="7"
        textLength="628" lengthAdjust="spacingAndGlyphs" fill="{t['text']}">SAMUEL MALKASIAN</text>
  <path d="M72 138H592" stroke="{a}" stroke-opacity="0.75" stroke-width="2"/>
  <text x="72" y="178" font-size="17" letter-spacing="3.4" fill="{t['muted']}">FOUNDER AND CHIEF TECHNOLOGY OFFICER, CARPATHIAN</text>
  <text x="72" y="208" font-size="17" letter-spacing="3.4" fill="{t['muted']}">CYBER WARFARE OFFICER, U.S. ARMY / FORMERLY APPLE</text>
  <g>
    <text x="72" y="254" font-size="17" fill="{a}">$</text>
    <text x="96" y="254" font-size="17" letter-spacing="0.6" textLength="520" lengthAdjust="spacingAndGlyphs" fill="{t['text']}">cloud infrastructure, platform security, efficient ml</text>
    <rect class="caret" x="628" y="240" width="10" height="19" fill="{a}"/>
  </g>
</g>
</svg>
"""


CARD_CSS = """
  .blob{animation:drift 24s ease-in-out infinite alternate}
  @keyframes drift{from{transform:translate(0,0)}to{transform:translate(-30px,18px)}}
  .glint{animation:glint 11s cubic-bezier(.4,0,.2,1) infinite}
  @keyframes glint{0%{transform:translateX(0)}55%,100%{transform:translateX(880px)}}
  @media (prefers-reduced-motion:reduce){*{animation:none!important}}
"""


TILES = [
    ("carpathian", "CARPATHIAN", "Cloud, software, AI hosting"),
    ("veritate", "VERITATE", "LLM engine in C"),
    ("signature", "FREE SIGNATURE CO", "Email signature builder"),
    ("synevyr", "SYNEVYR AI", "Cross-region AI harness"),
]


def tile(t, cid, wordmark, line):
    """Wordmark, hairline, one line. Nothing else earns its place at this size."""
    w, h = 300, 150
    a = t["accent"]
    fs = max(13.0, min(21.0, 236 / (len(wordmark) * 0.76)))
    tl = min(236, len(wordmark) * fs * 0.76)
    return f"""<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {w} {h}" width="{w}" height="{h}" role="img" aria-label="{wordmark}, {line}">
<style>{CARD_CSS}</style>
{defs(t, w, h, [(150, 150, 150, 90, a)])}
{glass(8, 8, 284, 134, 16, t, cid)}
<g font-family="{MONO}">
  <text x="30" y="66" font-size="{fs:.1f}" font-weight="600" letter-spacing="{fs * 0.16:.2f}"
        textLength="{tl:.0f}" lengthAdjust="spacingAndGlyphs" fill="{t['text']}">{wordmark}</text>
  <path d="M30 84H62" stroke="{a}" stroke-opacity="0.9" stroke-width="2"/>
  <text x="30" y="112" font-size="13.5" letter-spacing="0.2" fill="{t['muted']}">{line}</text>
</g>
</svg>
"""


FEATURE_CSS = """
  .blob{animation:drift 28s ease-in-out infinite alternate}
  @keyframes drift{from{transform:translate(0,0)}to{transform:translate(-30px,18px)}}
  .glint{animation:glint 12s cubic-bezier(.4,0,.2,1) infinite}
  @keyframes glint{0%{transform:translateX(0)}55%,100%{transform:translateX(860px)}}
  .cell{animation:fire 4.6s ease-in-out infinite}
  @keyframes fire{0%,22%,100%{opacity:var(--o)}7%{opacity:1}}
  .halo{animation:halo 4s ease-out infinite}
  @keyframes halo{0%,6%{opacity:.85;r:4}40%,100%{opacity:0;r:17}}
  .caret{animation:caret 1.15s steps(1) infinite}
  @keyframes caret{0%,50%{opacity:1}51%,100%{opacity:0}}
  @media (prefers-reduced-motion:reduce){*{animation:none!important}}
"""

W, H = 580, 230


def _feature_text(t, cid, wordmark, sub, term, term_len):
    """Shared left column. Text is width-capped so it can never reach the artwork."""
    pink = t["pink"]
    return f"""{glass(8, 8, 564, 214, 18, t, cid)}
<g font-family="{MONO}">
  <text x="32" y="72" font-size="25" font-weight="600" letter-spacing="4.2"
        textLength="{len(wordmark) * 20:.0f}" lengthAdjust="spacingAndGlyphs" fill="{t['text']}">{wordmark}</text>
  <path d="M32 90H122" stroke="{pink}" stroke-opacity="0.9" stroke-width="2"/>
  <text x="32" y="120" font-size="14" letter-spacing="0.3" fill="{t['muted']}">{sub}</text>
  <text x="32" y="160" font-size="14" fill="{pink}">$</text>
  <text x="50" y="160" font-size="14" letter-spacing="0.5" textLength="{term_len}"
        lengthAdjust="spacingAndGlyphs" fill="{t['text']}">{term}</text>
  <rect class="caret" x="{50 + term_len + 7}" y="148" width="8" height="16" fill="{pink}"/>
</g>"""


def veritate(t):
    """An activation front crossing a weight matrix, which is what the engine does."""
    import random

    rng = random.Random(11)
    pink = t["pink"]
    cols, rows, pitch, size = 12, 5, 17, 11
    x0, y0 = 348, 73
    span = (cols - 1) + (rows - 1) * 0.8
    cells = ""
    for c in range(cols):
        for r in range(rows):
            phase = (c + r * 0.8) / span + rng.uniform(-0.035, 0.035)
            rest = 0.12 + rng.random() * 0.18
            cells += (
                f'<rect class="cell" x="{x0 + c * pitch}" y="{y0 + r * pitch}" '
                f'width="{size}" height="{size}" rx="2.5" fill="{pink}" '
                f'style="--o:{rest:.2f};opacity:{rest:.2f};animation-delay:{-phase * 4.6:.2f}s"/>'
            )
    return f"""<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {W} {H}" width="{W}" height="{H}" role="img" aria-label="Veritate, LLM training and inference hand written in C">
<style>{FEATURE_CSS}</style>
{defs(t, W, H, [(120, 210, 190, 130, pink), (500, 20, 180, 120, pink)])}
{_feature_text(t, "vp", "VERITATE", "LLM training and inference", "hand-written in c", 140)}
<g clip-path="url(#vp)">{cells}</g>
</svg>
"""


def synevyr(t):
    """Regions on a horizon, links arcing between them, traffic moving the routes."""
    pink = t["pink"]
    nodes = [(348, 199), (393, 185), (443, 180), (493, 185), (538, 199)]
    arcs = [
        ("s1", "M348 199Q420 108 493 185", "3.4s", "0s"),
        ("s2", "M393 185Q466 104 538 199", "4.2s", "-1.6s"),
        ("s3", "M443 180Q496 138 538 199", "2.8s", "-0.9s"),
    ]
    defs_arcs = "".join(f'<path id="{i}" fill="none" d="{d}"/>' for i, d, _, _ in arcs)
    strokes = "".join(f'<use href="#{i}" fill="none" stroke="url(#link)" stroke-width="1.6"/>' for i, _, _, _ in arcs)
    dots = "".join(
        f'<circle r="3.2" fill="{pink}"><animateMotion dur="{dur}" begin="{beg}" '
        f'repeatCount="indefinite"><mpath href="#{i}"/></animateMotion></circle>'
        for i, _, dur, beg in arcs
    )
    pts = "".join(f'<circle cx="{x}" cy="{y}" r="3.6" fill="{pink}"/>' for x, y in nodes)
    halos = (
        f'<circle class="halo" cx="443" cy="180" r="4" fill="none" stroke="{pink}" style="animation-delay:-.4s"/>'
        f'<circle class="halo" cx="538" cy="199" r="4" fill="none" stroke="{pink}" style="animation-delay:-2.2s"/>'
    )
    return f"""<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {W} {H}" width="{W}" height="{H}" role="img" aria-label="Synevyr AI, cross region AI connectivity">
<style>{FEATURE_CSS}</style>
<defs>{defs_arcs}
  <linearGradient id="link" x1="0" y1="0" x2="1" y2="0">
    <stop offset="0" stop-color="{pink}" stop-opacity="0.12"/>
    <stop offset="0.5" stop-color="{pink}" stop-opacity="0.95"/>
    <stop offset="1" stop-color="{pink}" stop-opacity="0.12"/>
  </linearGradient>
</defs>
{defs(t, W, H, [(120, 210, 190, 130, pink), (500, 20, 180, 120, pink)])}
{_feature_text(t, "sp", "SYNEVYR AI", "Cross-region AI connectivity", "routes that learn", 143)}
<g clip-path="url(#sp)">
  <path d="M193 430A250 250 0 0 1 693 430" fill="none" stroke="{pink}" stroke-opacity="0.32"/>
  {strokes}{pts}{halos}{dots}
</g>
</svg>
"""


CAPABILITIES = [
    ("LANGUAGES", ["Python", "Go", "Rust", "C", "TypeScript"], False),
    ("BACKEND", ["Flask", "Celery", "SQLAlchemy", "MySQL", "Redis"], False),
    ("FRONTEND", ["Next.js", "React", "Tailwind"], False),
    ("INFRASTRUCTURE", ["Proxmox VE", "Docker", "Linux", "WireGuard"], False),
    ("SECURITY", ["Intrusion Detection", "Threat Intel", "RBAC", "TOTP 2FA", "CSP"], False),
    ("AI AND ML", ["PyTorch", "CPU Inference", "Training Pipelines"], True),
]

STACK_CSS = """
  .blob{animation:drift 30s ease-in-out infinite alternate}
  @keyframes drift{from{transform:translate(0,0)}to{transform:translate(40px,22px)}}
  .chip{animation:scan 8s ease-in-out infinite}
  @keyframes scan{0%,24%,100%{stroke-opacity:var(--s)}8%{stroke-opacity:0.9}}
  .lbl{animation:lit 8s ease-in-out infinite}
  @keyframes lit{0%,24%,100%{opacity:.76}8%{opacity:1}}
  @media (prefers-reduced-motion:reduce){*{animation:none!important}}
"""


def stack(t):
    """Capability by domain. The row labels are the point: breadth, organised."""
    w = 900
    label_x, chip_x0 = 176, 206
    row_h, gap, pad = 46, 14, 34
    h = pad * 2 + len(CAPABILITIES) * row_h + (len(CAPABILITIES) - 1) * gap
    rows = ""
    for r, (label, items, is_research) in enumerate(CAPABILITIES):
        a = t["pink"] if is_research else t["accent"]
        y = pad + r * (row_h + gap)
        delay = f"{-r / len(CAPABILITIES) * 8:.2f}s"
        rows += (
            f'<text class="lbl" x="{label_x}" y="{y + 29}" font-size="12.5" letter-spacing="2.2" '
            f'text-anchor="end" fill="{t["muted"]}" style="animation-delay:{delay}">{label}</text>'
        )
        x = chip_x0
        for item in items:
            cw = len(item) * 9.0 + 30
            rows += (
                f'<rect class="chip" x="{x:.0f}" y="{y}" width="{cw:.0f}" height="{row_h}" rx="12" '
                f'fill="{t["panel"]}" fill-opacity="{t["chip_op"]}" stroke="{a}" '
                f'style="--s:{t["stroke_op"]};stroke-opacity:{t["stroke_op"]};animation-delay:{delay}"/>'
                f'<text x="{x + cw / 2:.0f}" y="{y + 29}" font-size="15" letter-spacing="0.4" '
                f'text-anchor="middle" fill="{t["text"]}">{item}</text>'
            )
            x += cw + 12
    return f"""<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {w} {h}" width="{w}" height="{h}" role="img" aria-label="Capability by domain">
<style>{STACK_CSS}</style>
{defs(t, w, h, [(120, h, 240, 140, t["accent"]), (790, 0, 220, 140, t["pink"])])}
<path d="M{label_x + 16} {pad}V{h - pad}" stroke="{t["stroke"]}" stroke-opacity="{t['stroke_op']}"/>
<g font-family="{MONO}">{rows}</g>
</svg>
"""


def main():
    OUT.mkdir(exist_ok=True)
    for name, t in THEMES.items():
        (OUT / f"header-{name}.svg").write_text(header(t))
        (OUT / f"stack-{name}.svg").write_text(stack(t))
        (OUT / f"veritate-{name}.svg").write_text(veritate(t))
        (OUT / f"synevyr-{name}.svg").write_text(synevyr(t))
        for key, mark, line in TILES:
            (OUT / f"tile-{key}-{name}.svg").write_text(tile(t, f"t{key}", mark, line))
    print(f"wrote {len(list(OUT.glob('*.svg')))} assets to {OUT}")


if __name__ == "__main__":
    main()
