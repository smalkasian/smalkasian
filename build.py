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
        "base": "#0E141C",
        "grid": "#FFFFFF",
        "grid_op": "0.045",
        "panel": "#FFFFFF",
        "panel_op": "0.055",
        "stroke": "#FFFFFF",
        "stroke_op": "0.14",
        "sheen": "#FFFFFF",
        "sheen_op": "0.38",
        "sweep_hi": "#FFFFFF",
        "sweep_hi_op": "0.10",
        "sweep_lo": "#0B0F17",
        "sweep_lo_op": "0",
        "text": "#E9EFF7",
        "muted": "#8C9BB0",
        "accent": "#4DB6F7",
        "accent2": "#1B8FF2",
        "pink": "#F11C6B",
        "green": "#4ADE80",
        "blob_op": "0.10",
        "wedge_op": "0.24",
        "grain_op": "0.05",
        "chip_op": "0.045",
    },
    "light": {
        "base": "#F4F7FB",
        "grid": "#0F172A",
        "grid_op": "0.055",
        "panel": "#FFFFFF",
        "panel_op": "0.72",
        "stroke": "#0F172A",
        "stroke_op": "0.14",
        "sheen": "#FFFFFF",
        "sheen_op": "0.85",
        "sweep_hi": "#FFFFFF",
        "sweep_hi_op": "0.34",
        "sweep_lo": "#0F172A",
        "sweep_lo_op": "0.04",
        "text": "#0B1220",
        "muted": "#55627A",
        "accent": "#0F6FC4",
        "accent2": "#0066CC",
        "pink": "#C7124F",
        "green": "#15803D",
        "blob_op": "0.07",
        "wedge_op": "0.15",
        "grain_op": "0.035",
        "chip_op": "0.42",
    },
}


def defs(t):
    """Filter, gradient and pattern definitions only.

    Nothing here paints. The canvas stays transparent so GitHub's own background
    shows through; every pixel of surface is drawn by glass(), inside its mask.
    """
    return f"""<defs>
  <filter id="soft" x="-60%" y="-60%" width="220%" height="220%">
    <feGaussianBlur stdDeviation="64"/>
  </filter>
  <filter id="edge-soft" x="-25%" y="-25%" width="150%" height="150%">
    <feGaussianBlur stdDeviation="7"/>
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
    <stop offset="0" stop-color="{t['sweep_lo']}" stop-opacity="0"/>
    <stop offset="0.34" stop-color="{t['sweep_lo']}" stop-opacity="{t['sweep_lo_op']}"/>
    <stop offset="0.5" stop-color="{t['sweep_hi']}" stop-opacity="{t['sweep_hi_op']}"/>
    <stop offset="0.66" stop-color="{t['sweep_lo']}" stop-opacity="{t['sweep_lo_op']}"/>
    <stop offset="1" stop-color="{t['sweep_lo']}" stop-opacity="0"/>
  </linearGradient>
  <radialGradient id="wedge" gradientUnits="userSpaceOnUse" cx="1215" cy="158" r="440">
    <stop offset="0" stop-color="{t['accent']}" stop-opacity="{t['wedge_op']}"/>
    <stop offset="0.45" stop-color="{t['accent']}" stop-opacity="{float(t['wedge_op']) * 0.6:.3f}"/>
    <stop offset="1" stop-color="{t['accent']}" stop-opacity="0"/>
  </radialGradient>
  <pattern id="grid" width="34" height="34" patternUnits="userSpaceOnUse">
    <path d="M34 0H0V34" fill="none" stroke="{t['grid']}" stroke-opacity="{t['grid_op']}" stroke-width="1"/>
  </pattern>
</defs>"""


def glass(x, y, w, h, r, t, cid, blobs=(), glint=None):
    """One frosted surface, and the only thing in these files that paints.

    Everything - base tint, colour blobs, grid, sheen, grain, border - lives inside
    a blurred mask, so the panel dissolves at its edges instead of ending on a hard
    rectangle. Outside the mask the canvas is transparent and GitHub's own page
    colour shows through, which is what makes these read as part of the page rather
    than as images pasted onto it.

    `glint` is an inline style overriding the specular pass timing, or None to omit
    it. Omit it on anything small: a highlight travelling 300px is a twitch, not a
    material, and four of them firing together is a tic.
    """
    blob_markup = "".join(
        f'<ellipse class="blob b{i}" cx="{b[0]}" cy="{b[1]}" rx="{b[2]}" ry="{b[3]}" '
        f'fill="{b[4]}" opacity="{t["blob_op"]}"/>'
        for i, b in enumerate(blobs)
    )
    sweep = ""
    if glint is not None:
        sweep = (
            f'<g class="glint" style="{glint}">'
            f'<rect x="{x - 150}" y="{y}" width="120" height="{h}" '
            f'transform="skewX(-14)" fill="url(#sweep)"/></g>'
        )
    return f"""<clipPath id="{cid}"><rect x="{x}" y="{y}" width="{w}" height="{h}" rx="{r}"/></clipPath>
<mask id="m{cid}">
  <rect x="{x}" y="{y}" width="{w}" height="{h}" rx="{r}" fill="#FFFFFF" filter="url(#edge-soft)"/>
</mask>
<g mask="url(#m{cid})">
  <g clip-path="url(#{cid})">
    <rect x="{x}" y="{y}" width="{w}" height="{h}" fill="{t['base']}"/>
    <g filter="url(#soft)">{blob_markup}</g>
    <rect x="{x}" y="{y}" width="{w}" height="{h}" fill="url(#grid)"/>
    <rect x="{x}" y="{y}" width="{w}" height="{h * 0.55:.0f}" fill="url(#edge)" opacity="0.10"/>
    <rect x="{x}" y="{y}" width="{w}" height="{h}" filter="url(#grain)" opacity="{t['grain_op']}"/>
    {sweep}
  </g>
  <rect x="{x}" y="{y}" width="{w}" height="{h}" rx="{r}" fill="none"
        stroke="{t['stroke']}" stroke-opacity="{t['stroke_op']}" stroke-width="1"/>
</g>"""


HEADER_CSS = """
  .blob{animation:drift 26s ease-in-out infinite alternate}
  .b1{animation-duration:31s;animation-direction:alternate-reverse}
  @keyframes drift{from{transform:translate(0,0)}to{transform:translate(46px,-26px)}}
  .glint{animation:glint 21s linear infinite}
  @keyframes glint{0%,95%{transform:translateX(0)}100%{transform:translateX(1400px)}}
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
    return f"""<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {w} {h}" width="{w}" height="{h}" role="img" aria-label="Samuel Malkasian, founder of Carpathian and commissioned cyber warfare officer">
<style>{HEADER_CSS}</style>
{defs(t)}
{glass(28, 28, 1144, 264, 22, t, "gp", blobs, glint="")}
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
  <g fill="{t['pink']}">
    <circle cx="1000" cy="100" r="2.5" opacity="0.85"/>
    <circle cx="890" cy="222" r="2.5" opacity="0.85"/>
    <circle cx="1064" cy="244" r="2.5" opacity="0.85"/>
    <circle class="blip" cx="1000" cy="100" r="3" fill="none" stroke="{t['pink']}" style="animation-delay:-2.1s"/>
    <circle class="blip" cx="890" cy="222" r="3" fill="none" stroke="{t['pink']}" style="animation-delay:-6.4s"/>
    <circle class="blip" cx="1064" cy="244" r="3" fill="none" stroke="{t['pink']}" style="animation-delay:-9.2s"/>
  </g>
</g>
<g font-family="{MONO}">
  <text x="72" y="112" font-size="52" font-weight="600" letter-spacing="7"
        textLength="628" lengthAdjust="spacingAndGlyphs" fill="{t['text']}">SAMUEL MALKASIAN</text>
  <path d="M72 138H592" stroke="{a}" stroke-opacity="0.75" stroke-width="2"/>
  <text x="72" y="178" font-size="17" letter-spacing="3.4" fill="{t['muted']}">FOUNDER, CARPATHIAN</text>
  <text x="72" y="208" font-size="17" letter-spacing="3.4" fill="{t['muted']}">COMMISSIONED CYBER WARFARE OFFICER, U.S. ARMY</text>
  <g>
    <text x="72" y="254" font-size="17" fill="{a}">$</text>
    <text x="96" y="254" font-size="17" letter-spacing="0.6" textLength="520" lengthAdjust="spacingAndGlyphs" fill="{t['text']}">cloud infrastructure, platform security, efficient ml</text>
    <rect class="caret" x="628" y="240" width="10" height="19" fill="{a}"/>
  </g>
</g>
</svg>
"""


CARPATHIAN_CSS = """
  .blob{animation:drift 30s ease-in-out infinite alternate}
  @keyframes drift{from{transform:translate(0,0)}to{transform:translate(-34px,20px)}}
  .led{animation:blink 2.6s steps(1) infinite}
  @keyframes blink{0%,62%{opacity:1}63%,100%{opacity:0.22}}
  @media (prefers-reduced-motion:reduce){*{animation:none!important}}
"""


def carpathian(t):
    """The company leads, full width: two racks of servers.

    Each rack is a frame holding six 1U units, and each unit is mostly vent slats -
    that is what separates a server from a disk shelf. Green is the only colour on
    the page outside the brand palette, which is exactly why the status LEDs read as
    hardware state instead of decoration: one solid power light per unit, one
    blinking on its own clock for activity.
    """
    import random

    rng = random.Random(3)
    w, h = 1200, 230
    a, g = t["accent"], t["green"]
    rack_w, rack_h, rack_y = 240, 120, 55
    unit_h, unit_gap = 14, 3
    rails = ""
    for rack_x in (620, 880):
        rails += (
            f'<rect x="{rack_x}" y="{rack_y}" width="{rack_w}" height="{rack_h}" rx="4" '
            f'fill="{a}" fill-opacity="0.04" stroke="{a}" stroke-opacity="0.34"/>'
        )
        for u in range(6):
            uy = rack_y + 9 + u * (unit_h + unit_gap)
            cy = uy + unit_h / 2
            rails += (
                f'<rect x="{rack_x + 8}" y="{uy}" width="{rack_w - 16}" height="{unit_h}" rx="2" '
                f'fill="{a}" fill-opacity="0.07" stroke="{a}" stroke-opacity="0.22"/>'
            )
            rails += f'<circle cx="{rack_x + 16}" cy="{cy:.0f}" r="1.9" fill="{g}"/>'
            rails += (
                f'<circle class="led" cx="{rack_x + 24}" cy="{cy:.0f}" r="1.9" fill="{g}" '
                f'style="animation-duration:{rng.uniform(1.7, 3.6):.2f}s;'
                f'animation-delay:{-rng.uniform(0, 3.6):.2f}s"/>'
            )
            for sx in range(rack_x + 36, rack_x + rack_w - 14, 8):
                rails += (
                    f'<rect x="{sx}" y="{uy + 4}" width="2" height="{unit_h - 8}" '
                    f'fill="{a}" fill-opacity="0.30"/>'
                )
    return f"""<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {w} {h}" width="{w}" height="{h}" role="img" aria-label="Carpathian, cloud hosting, software development, AI hosting, threat intelligence">
<style>{CARPATHIAN_CSS}</style>
{defs(t)}
{glass(28, 16, 1144, 198, 18, t, "cp", [(200, 30, 280, 170, a), (1030, 220, 240, 150, t['accent2'])])}
<g font-family="{MONO}">
  <text x="72" y="86" font-size="30" font-weight="600" letter-spacing="5"
        textLength="{len('CARPATHIAN') * 23}" lengthAdjust="spacingAndGlyphs" fill="{t['text']}">CARPATHIAN</text>
  <path d="M72 106H176" stroke="{a}" stroke-opacity="0.9" stroke-width="2"/>
  <text x="72" y="138" font-size="15" letter-spacing="0.3" fill="{t['muted']}">Cloud hosting, software development, AI hosting</text>
  <text x="72" y="162" font-size="15" letter-spacing="0.3" fill="{t['muted']}">Threat intelligence and applied research</text>
</g>
<g clip-path="url(#cp)">{rails}</g>
</svg>
"""


_FEATURE_CSS = """
  .blob{animation:drift 28s ease-in-out infinite alternate}
  @keyframes drift{from{transform:translate(0,0)}to{transform:translate(-30px,18px)}}
  .tok{animation:decode 6s linear infinite;fill:__PINK__}
  @keyframes decode{
    0%{opacity:.09;fill:__PINK__}
    2%{opacity:1;fill:__ACCENT__}
    8%{opacity:.44;fill:__PINK__}
    90%{opacity:.44;fill:__PINK__}
    100%{opacity:.09;fill:__PINK__}
  }
  .halo{animation:halo 4s ease-out infinite}
  @keyframes halo{0%,6%{opacity:.85;r:4}40%,100%{opacity:0;r:17}}
  @media (prefers-reduced-motion:reduce){*{animation:none!important}}
"""


def feature_css(t):
    """Theme colours have to reach the keyframes: the decode flash animates `fill`,
    so the token that is being emitted is blue while every settled token is pink."""
    return _FEATURE_CSS.replace("__PINK__", t["pink"]).replace("__ACCENT__", t["accent"])

W, H = 580, 230


def _feature_text(t, cid, wordmark, sub, sub2):
    """Shared left column. Both sub lines must stay under ~34 characters: the artwork
    starts at x=348 and nothing here is allowed to reach it."""
    pink = t["pink"]
    return f"""{glass(8, 8, 564, 214, 18, t, cid, [(120, 210, 190, 130, pink), (500, 20, 180, 120, pink)])}
<g font-family="{MONO}">
  <text x="32" y="87" font-size="25" font-weight="600" letter-spacing="4.2"
        textLength="{len(wordmark) * 20:.0f}" lengthAdjust="spacingAndGlyphs" fill="{t['text']}">{wordmark}</text>
  <path d="M32 105H122" stroke="{pink}" stroke-opacity="0.9" stroke-width="2"/>
  <text x="32" y="135" font-size="14" letter-spacing="0.3" fill="{t['muted']}">{sub}</text>
  <text x="32" y="157" font-size="14" letter-spacing="0.3" fill="{t['muted']}">{sub2}</text>
</g>"""


def veritate(t):
    """Autoregressive decoding: tokens landing one at a time, in reading order.

    The last row is deliberately short - a sequence mid-generation, not a finished
    block. Settled tokens are pink; the one being emitted flashes blue, so the
    moving front is the only blue on the card. Delays run backwards off the total
    count, which is what makes the front travel left to right rather than right to
    left.
    """
    pink = t["pink"]
    pitch, size, period = 15, 11, 6.0
    x0, y0 = 352, 80
    lengths = [13, 13, 13, 13, 7]
    total = sum(lengths)
    cells, i = "", 0
    for r, n in enumerate(lengths):
        for c in range(n):
            cells += (
                f'<rect class="tok" x="{x0 + c * pitch}" y="{y0 + r * pitch}" '
                f'width="{size}" height="{size}" rx="2.5" fill="{pink}" '
                f'style="opacity:.44;animation-delay:{-(1 - i / total) * period:.2f}s"/>'
            )
            i += 1
    return f"""<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {W} {H}" width="{W}" height="{H}" role="img" aria-label="Veritate, an open source LLM training platform written in Python and C">
<style>{feature_css(t)}</style>
{defs(t)}
{_feature_text(t, "vp", "VERITATE", "Open-source LLM training platform", "Written in Python and C")}
<g clip-path="url(#vp)">{cells}</g>
</svg>
"""


def synevyr(t):
    """Remote regions on a star mesh: a hub every region reaches, plus edges between
    neighbours so no region depends on the hub alone.

    Regions are pink and stationary; only the traffic moving between them is blue,
    so the blue is always the thing in motion. The ring is complete - every adjacent
    pair joined, not a subset - because a partial ring reads as broken links rather
    than as a mesh.
    """
    pink, a = t["pink"], t["accent"]
    hub = (455, 118)
    # Five ring nodes, not six: with an even count the opposite pairs sit collinear
    # with the hub and those two spokes read as one line drawn straight through it.
    ring = [(455, 60), (381, 100), (409, 165), (501, 165), (529, 100)]
    nodes = [hub] + ring
    links = [(0, i) for i in range(1, 6)] + [(1, 2), (2, 3), (3, 4), (4, 5), (5, 1)]
    routed = {0: ("1.7s", "0s"), 3: ("2.1s", "-0.7s"), 7: ("1.4s", "-1.1s")}
    paths = "".join(
        f'<path id="m{k}" fill="none" d="M{nodes[i][0]} {nodes[i][1]}L{nodes[j][0]} {nodes[j][1]}"/>'
        for k, (i, j) in enumerate(links)
    )
    strokes = "".join(
        f'<use href="#m{k}" fill="none" stroke="{pink}" stroke-width="{1.6 if k in routed else 1}" '
        f'stroke-opacity="{0.55 if k in routed else 0.20}"/>'
        for k in range(len(links))
    )
    dots = "".join(
        f'<circle r="3" fill="{a}"><animateMotion dur="{dur}" begin="{beg}" '
        f'repeatCount="indefinite"><mpath href="#m{k}"/></animateMotion></circle>'
        for k, (dur, beg) in routed.items()
    )
    pts = "".join(
        f'<circle cx="{x}" cy="{y}" r="{9 if i == 0 else 7}" fill="{pink}" fill-opacity="0.14"/>'
        f'<circle cx="{x}" cy="{y}" r="{4.6 if i == 0 else 3.4}" fill="{pink}"/>'
        for i, (x, y) in enumerate(nodes)
    )
    halos = (
        f'<circle class="halo" cx="455" cy="118" r="4" fill="none" stroke="{pink}" style="animation-delay:-.4s"/>'
        f'<circle class="halo" cx="409" cy="165" r="4" fill="none" stroke="{pink}" style="animation-delay:-2.2s"/>'
    )
    return f"""<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {W} {H}" width="{W}" height="{H}" role="img" aria-label="Synevyr AI, remote regions connected over a star mesh">
<style>{feature_css(t)}</style>
<defs>{paths}</defs>
{defs(t)}
{_feature_text(t, "sp", "SYNEVYR AI", "Cross-region AI connectivity", "Routes that learn")}
<g clip-path="url(#sp)">
  {strokes}{pts}{halos}{dots}
</g>
</svg>
"""


CAPABILITIES = [
    ("LANGUAGES", ["Python", "Go", "Rust", "C", "Assembly", "TypeScript", "JavaScript"], False),
    ("BACKEND", ["Flask", "Celery", "SQLAlchemy", "MySQL", "Redis"], False),
    ("FRONTEND", ["Next.js", "React", "Tailwind", "shadcn/ui", "Framer Motion", "Zustand"], False),
    ("INFRASTRUCTURE", ["AWS", "Azure", "GCP", "Carpathian Cloud", "Kubernetes", "Terraform"], False),
    ("SECURITY", ["Offensive Operations", "Defensive Operations", "Threat Hunting", "Forensics"], False),
    ("AI AND ML", ["PyTorch", "CUDA", "Flash Attention", "vLLM", "llama.cpp", "GGUF", "QLoRA"], True),
]

STACK_CSS = """
  .blob{animation:drift 30s ease-in-out infinite alternate}
  @keyframes drift{from{transform:translate(0,0)}to{transform:translate(40px,22px)}}
  .chip{animation:scan 10s ease-in-out infinite}
  @keyframes scan{0%,18%,100%{stroke-opacity:var(--s)}6%{stroke-opacity:0.9}}
  .lbl{animation:lit 10s ease-in-out infinite}
  @keyframes lit{0%,18%,100%{opacity:.76}6%{opacity:1}}
  @media (prefers-reduced-motion:reduce){*{animation:none!important}}
"""


def stack(t):
    """Capability by domain. The row labels are the point: breadth, organised.

    Every chip gets its own period and phase from a seeded RNG, so the highlight
    scatters instead of sweeping row by row - a synchronised row reads as a machine
    scanning a list, which draws the eye to the motion rather than the words. The
    seed is fixed so a rebuild doesn't churn the diff.
    """
    import random

    rng = random.Random(7)
    w = 960
    label_x, chip_x0 = 176, 206
    row_h, gap, pad = 46, 14, 34
    h = pad * 2 + len(CAPABILITIES) * row_h + (len(CAPABILITIES) - 1) * gap
    rows = ""

    def timing():
        dur = rng.uniform(7.5, 13.0)
        return f"animation-duration:{dur:.2f}s;animation-delay:{-rng.uniform(0, dur):.2f}s"

    for r, (label, items, is_research) in enumerate(CAPABILITIES):
        a = t["pink"] if is_research else t["accent"]
        y = pad + r * (row_h + gap)
        rows += (
            f'<text class="lbl" x="{label_x}" y="{y + 29}" font-size="12.5" letter-spacing="2.2" '
            f'text-anchor="end" fill="{t["muted"]}" style="{timing()}">{label}</text>'
        )
        x = chip_x0
        for item in items:
            cw = len(item) * 9.0 + 30
            rows += (
                f'<rect class="chip" x="{x:.0f}" y="{y}" width="{cw:.0f}" height="{row_h}" rx="12" '
                f'fill="{t["panel"]}" fill-opacity="{t["chip_op"]}" stroke="{a}" '
                f'style="--s:{t["stroke_op"]};stroke-opacity:{t["stroke_op"]};{timing()}"/>'
                f'<text x="{x + cw / 2:.0f}" y="{y + 29}" font-size="15" letter-spacing="0.4" '
                f'text-anchor="middle" fill="{t["text"]}">{item}</text>'
            )
            x += cw + 12
    return f"""<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {w} {h}" width="{w}" height="{h}" role="img" aria-label="Capability by domain">
<style>{STACK_CSS}</style>
{defs(t)}
<path d="M{label_x + 16} {pad}V{h - pad}" stroke="{t["stroke"]}" stroke-opacity="{t['stroke_op']}"/>
<g font-family="{MONO}">{rows}</g>
</svg>
"""


def main():
    OUT.mkdir(exist_ok=True)
    for name, t in THEMES.items():
        (OUT / f"header-{name}.svg").write_text(header(t))
        (OUT / f"stack-{name}.svg").write_text(stack(t))
        (OUT / f"carpathian-{name}.svg").write_text(carpathian(t))
        (OUT / f"veritate-{name}.svg").write_text(veritate(t))
        (OUT / f"synevyr-{name}.svg").write_text(synevyr(t))
    print(f"wrote {len(list(OUT.glob('*.svg')))} assets to {OUT}")


if __name__ == "__main__":
    main()
