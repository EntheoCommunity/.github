#!/usr/bin/env python3
"""draw-puzzle-banner.py: Entheo Community's motion banner, drawn from the community's own mark (Dec 20, 2026).

    python3 -I scripts/draw-puzzle-banner.py --mark mark-640.webp --cairo cairo-latin.woff2 \
        --nunito nunito-latin.woff2 --theme dark --out raw-dark.svg
    python3 -I make-banner.py --again 180 --from raw-dark.svg --out profile/assets/banner-dark.svg

Inputs (profile/assets/PROVENANCE.md says each one): mark-640.webp is brand-assets/logo/entheo-community-mark-1671.png
scaled to 640 by 640 (Lanczos, WebP quality 88), its colours and shapes untouched; the two fonts are the latin files
of Cairo and Nunito, the typefaces of the community's own site, as entheocommunity.github.io's build serves them.
make-banner.py is drasticstatic/my-template's scripts/make-banner.py (the three-minute repeat).

The mark is never redrawn: one web-size copy of the community's own picture is embedded once, and thirteen
clip-path windows onto it are the puzzle pieces (a keystone, six pieces of the star, six of the petals). They slide
in and click together; at the click the whole, unclipped picture takes their place, so the finished frame is the
mark exactly as the community's site serves it, with no seams. Then the name and the community's own first sentence
fade in where they stand (the words never move).

House rules kept (my-template/scripts/make-banner.py): motion only inside @media (prefers-reduced-motion:
no-preference), everything outside it in its finished state; no script, no filter, no outside request; an opaque
ground. Every timed animation starts at 0 s and carries its own timeline, so make-banner.py --again 180 --from
winds the whole picture back together (it comes apart, then puts itself together again) every three minutes.
"""
import argparse
import base64
import math
import pathlib
import random

W, H = 1280, 400
CX, CY = 236.0, 200.0           # the mark's centre on the banner
S = 324.0                        # the mark's square, in banner units
MARK_PX = 1671.0
M_CX, M_CY, M_R = 836.0, 835.5, 832.0   # the mark's own centre and radius, in its pixels (measured)
K = S / MARK_PX
IMG_X, IMG_Y = CX - M_CX * K, CY - M_CY * K
R = M_R * K
R1, R2, R3 = 0.30 * R, 0.70 * R, 1.004 * R
T = 6.6                          # the opening, in seconds
CLICK = 4.55

THEMES = {
    "dark": dict(g0="#1b251c", g1="#10171b", glow="#853943", glow_o=".34", kicker="#d4bfbf", title="#f0ffeb",
                 text="#d2e0ce", foot="#9fb29a", seam="#f0ffeb", seam_o=".8", shade="#000000", shade_o=".42",
                 ring="#f0ffeb", rail=("#384820", "#548442", "#853943", "#f0ffeb")),
    "light": dict(g0="#f8fcf5", g1="#edf5e8", glow="#853943", glow_o=".10", kicker="#853943", title="#721212",
                  text="#3b2a2a", foot="#5c6b56", seam="#721212", seam_o=".55", shade="#3a0909", shade_o=".22",
                  ring="#548442", rail=("#384820", "#548442", "#853943", "#a0201c")),
}

SENTENCE = ["Entheo Community is a nationwide fellowship of",
            "individuals for whom entheogens and nature immersion",
            "are part of a spiritual way of life."]


def pol(r, deg):
    a = math.radians(deg)
    return (CX + r * math.cos(a), CY + r * math.sin(a))


def bez(p0, p1, p2, p3, n=9):
    out = []
    for i in range(1, n + 1):
        t = i / n
        m = 1 - t
        out.append(tuple(m ** 3 * p0[q] + 3 * m * m * t * p1[q] + 3 * m * t * t * p2[q] + t ** 3 * p3[q] for q in (0, 1)))
    return out


def tab(t, a, b, c, d, e):
    """A jigsaw tab along a unit edge: (u along, v out). After Draradech's jigsaw generator (public domain)."""
    P = [(0, 0), (0.2, a), (0.5 + b + d, -t + c), (0.5 - t + b, t + c), (0.5 - 2 * t + b - d, 3 * t + c),
         (0.5 + 2 * t + b - d, 3 * t + c), (0.5 + t + b, t + c), (0.5 + b + d, -t + c), (0.8, e), (1, 0)]
    return [P[0]] + bez(*P[0:4]) + bez(*P[3:7]) + bez(*P[6:10])


def jitter(rng, shift=0.0):
    return dict(t=rng.uniform(0.092, 0.104), a=rng.uniform(-0.02, 0.02), b=shift + rng.uniform(-0.02, 0.02),
                c=rng.uniform(-0.015, 0.015), d=rng.uniform(-0.02, 0.02), e=rng.uniform(-0.02, 0.02))


def radial_edge(deg, ra, rb, sign, j):
    p0, p1 = pol(ra, deg), pol(rb, deg)
    L = rb - ra
    tx, ty = (p1[0] - p0[0]) / L, (p1[1] - p0[1]) / L
    nx, ny = -ty * sign, tx * sign
    return [(p0[0] + u * L * tx + v * L * nx, p0[1] + u * L * ty + v * L * ny) for u, v in tab(**j)]


def arc_edge(r, da, db, sign, j):
    L = r * math.radians(db - da)
    return [pol(r + v * L * sign, da + u * (db - da)) for u, v in tab(**j)]


def plain_arc(r, da, db, step=2.0):
    n = max(2, int(abs(db - da) / step))
    return [pol(r, da + (db - da) * i / n) for i in range(n + 1)]


def chain(*edges):
    pts = list(edges[0])
    for e in edges[1:]:
        pts += list(e[1:])
    return pts[:-1]


def d_of(pts):
    return "M" + "L".join(f"{x:.1f} {y:.1f}" for x, y in pts) + "Z"


def pieces():
    rng = random.Random("Entheo Community")
    OC = [-75 + 60 * j for j in range(6)]   # outer cuts, in the gaps between the petals
    MCUT = [-45 + 60 * k for k in range(6)]  # cuts through the star, between its points
    B = [-75 + 30 * i for i in range(12)]    # the ring between star and petals, in twelve steps
    A1 = [arc_edge(R1, MCUT[k], MCUT[k] + 60, +1, jitter(rng)) for k in range(6)]
    RM = [radial_edge(MCUT[k], R1, R2, +1 if k % 2 == 0 else -1, jitter(rng, -0.05)) for k in range(6)]
    A2 = [arc_edge(R2, B[i], B[i] + 30, +1 if i % 2 == 0 else -1, jitter(rng)) for i in range(12)]
    RO = [radial_edge(OC[j], R2, R3, -1 if j % 2 == 0 else +1, jitter(rng, 0.07)) for j in range(6)]
    A3 = [plain_arc(R3, OC[j], OC[j] + 60) for j in range(6)]
    rev = lambda e: list(reversed(e))
    out = []
    for j in range(6):  # the petals: they come first, like a jigsaw's edge
        pts = chain(A2[2 * j], A2[(2 * j + 1) % 12], RO[(j + 1) % 6], rev(A3[j]), rev(RO[j]))
        out.append(("outer", j, OC[j] + 30, pts))
    for k in range(6):  # the star
        pts = chain(A1[k], RM[(k + 1) % 6], rev(A2[(2 * k + 2) % 12]), rev(A2[(2 * k + 1) % 12]), rev(RM[k]))
        out.append(("middle", k, MCUT[k] + 30, pts))
    out.append(("center", 0, -90, chain(*A1)))  # the keystone: the letter at the heart of the mark
    return out


def pct(t):
    return f"{max(0.0, min(100.0, t / T * 100)):.4g}%"


def build(mark_b64, mark_type, cairo_b64, nunito_b64, theme):
    th = THEMES[theme]
    ps = pieces()
    defs, shade_layer, piece_layer, css_frames, css_anim = [], [], [], [], []
    outer_order = [3, 4, 5, 0, 1, 2]   # start at the left and go round by the top, clockwise
    middle_order = [3, 4, 5, 0, 1, 2]
    for n, (ring, idx, mid_deg, pts) in enumerate(ps):
        defs.append(f'<path id="s{n}" d="{d_of(pts)}"/>')
        defs.append(f'<clipPath id="c{n}"><use href="#s{n}"/></clipPath>')
        gx = sum(p[0] for p in pts) / len(pts)
        gy = sum(p[1] for p in pts) / len(pts)
        if ring == "outer":
            t0, dur, dist, turn, sway = 0.15 + 0.22 * outer_order.index(idx), 1.15, 175.0, (-22 if idx % 2 else 20), 14
        elif ring == "middle":
            t0, dur, dist, turn, sway = 1.55 + 0.2 * middle_order.index(idx), 1.0, 140.0, (15 if idx % 2 else -13), -12
        else:
            t0, dur, dist, turn, sway = 3.6, 0.85, 0.0, 0, 0
        a = math.radians(mid_deg + sway)
        dx, dy = dist * math.cos(a), dist * math.sin(a)
        if ring == "center":
            start = "transform: translate(0px,-34px) rotate(0deg) scale(1.32)"
            end = "transform: translate(0px,0px) rotate(0deg) scale(1)"
            ease = "cubic-bezier(.3,.7,.35,1.18)"
        else:
            start = f"transform: translate({dx:.1f}px,{dy:.1f}px) rotate({turn}deg) scale(1)"
            end = "transform: translate(0px,0px) rotate(0deg) scale(1)"
            ease = "cubic-bezier(.2,.72,.3,1.14)"
        css_frames.append(
            f"@keyframes k{n} {{ 0%, {pct(t0)} {{ {start}; opacity: 0; animation-timing-function: {ease} }} "
            f"{pct(t0 + 0.32)} {{ opacity: 1 }} {pct(t0 + dur)} {{ {end} }} 100% {{ {end}; opacity: 1 }} }}")
        css_frames.append(
            f"@keyframes h{n} {{ 0%, {pct(t0)} {{ opacity: 0 }} {pct(t0 + 0.3)} {{ opacity: 1 }} "
            f"{pct(t0 + dur * 0.8)} {{ opacity: 1 }} {pct(t0 + dur)} {{ opacity: 0 }} 100% {{ opacity: 0 }} }}")
        css_anim.append(f".p{n} {{ animation: k{n} {T}s ease-in both; }}")
        css_anim.append(f".h{n} {{ animation: h{n} {T}s ease-in both; }}")
        origin = f"transform-origin: {gx:.1f}px {gy:.1f}px" if ring != "center" else f"transform-origin: {CX:.1f}px {CY:.1f}px"
        shade_layer.append(f'<g class="p{n}" style="{origin}"><use class="h{n} shd" href="#s{n}" x="5" y="8"/></g>')
        piece_layer.append(f'<g class="p{n}" style="{origin}"><g clip-path="url(#c{n})"><use href="#mk"/></g>'
                           f'<use class="seam" href="#s{n}"/></g>')

    def fade(name, t_in, t_full, a=0.0, b=1.0):
        return (f"@keyframes {name} {{ 0%, {pct(t_in)} {{ opacity: {a} }} {pct(t_full)} {{ opacity: {b} }} "
                f"100% {{ opacity: {b} }} }}")
    css_frames += [
        fade("whole", CLICK, CLICK + 0.2),
        fade("loose", CLICK + 0.2, CLICK + 0.45, 1, 0),
        f"@keyframes ring {{ 0%, {pct(CLICK)} {{ opacity: 0; transform: scale(1) }} {pct(CLICK + 0.05)} {{ opacity: .85; "
        f"transform: scale(1); animation-timing-function: cubic-bezier(.2,.6,.3,1) }} {pct(CLICK + 1.0)} {{ opacity: 0; "
        f"transform: scale(1.24) }} 100% {{ opacity: 0; transform: scale(1.24) }} }}",
        fade("w1", CLICK + 0.25, CLICK + 0.95),
        fade("w2", CLICK + 0.5, CLICK + 1.2),
        fade("w3", CLICK + 0.75, CLICK + 1.45),
        "@keyframes breathe { 0%, 100% { opacity: 1 } 50% { opacity: .62 } }",
    ]
    css_anim += [
        f".whole {{ animation: whole {T}s linear both; }}",
        f".loose {{ animation: loose {T}s linear both; }}",
        f".ring {{ animation: ring {T}s linear both; }}",
        f".w1 {{ animation: w1 {T}s ease-out both; }}",
        f".w2 {{ animation: w2 {T}s ease-out both; }}",
        f".w3 {{ animation: w3 {T}s ease-out both; }}",
        f".glow {{ animation: breathe 9s steps(54) {T}s infinite; }}",
    ]
    rail_w = W / 4
    rail = "".join(f'<rect x="{i * rail_w:.1f}" y="{H - 12}" width="{rail_w + 0.5:.1f}" height="12" fill="{c}"/>'
                   for i, c in enumerate(th["rail"]))
    tx = 448
    words = (
        f'<g class="w1"><text x="{tx}" y="96" class="kick" fill="{th["kicker"]}">ENTHEO COMMUNITY · ON GITHUB</text>'
        f'<text x="{tx - 3}" y="166" class="name" fill="{th["title"]}">Entheo Community</text></g>'
        f'<g class="w2" fill="{th["text"]}">' + "".join(
            f'<text x="{tx}" y="{216 + 33 * i}" class="line">{s}</text>' for i, s in enumerate(SENTENCE)) + "</g>"
        f'<text class="w3 foot" x="{tx}" y="{338}" fill="{th["foot"]}">In its own words, from entheo.community</text>')
    desc = ("Entheo Community's own mark comes together from thirteen puzzle pieces that slide in and click into "
            "place, and then the community's name and its own first sentence appear beside it: Entheo Community is a "
            "nationwide fellowship of individuals for whom entheogens and nature immersion are part of a spiritual way "
            "of life. In its own words, from entheo.community. With reduced motion, the finished picture shows at once.")
    style = f"""
    @font-face {{ font-family: "Entheo Display"; font-weight: 200 1000; src: url(data:font/woff2;base64,{cairo_b64}) format("woff2"); }}
    @font-face {{ font-family: "Entheo Text"; font-weight: 200 1000; src: url(data:font/woff2;base64,{nunito_b64}) format("woff2"); }}
    .kick {{ font: 700 17px "Entheo Text", "Nunito", system-ui, -apple-system, "Segoe UI", sans-serif; letter-spacing: 2.6px; }}
    .name {{ font: 700 66px "Entheo Display", "Cairo", system-ui, -apple-system, "Segoe UI", sans-serif; letter-spacing: -0.5px; }}
    .line {{ font: 400 23px "Entheo Text", "Nunito", system-ui, -apple-system, "Segoe UI", sans-serif; }}
    .foot {{ font: 600 15px "Entheo Text", "Nunito", system-ui, -apple-system, "Segoe UI", sans-serif; letter-spacing: .3px; }}
    .seam {{ fill: none; stroke: {th["seam"]}; stroke-opacity: {th["seam_o"]}; stroke-width: 1.5; stroke-linejoin: round; }}
    .shd {{ fill: {th["shade"]}; fill-opacity: {th["shade_o"]}; opacity: 0; }}
    .loose {{ opacity: 0; }}
    .ring {{ opacity: 0; transform-box: view-box; transform-origin: {CX:.1f}px {CY:.1f}px; }}
    /* Motion only for readers who have not asked for less. Outside this block everything is in its finished state. */
    @media (prefers-reduced-motion: no-preference) {{
      {chr(10).join("      " + a for a in css_anim).strip()}
    }}
    {chr(10).join("    " + f for f in css_frames).strip()}
  """
    svg = f"""<svg xmlns="http://www.w3.org/2000/svg" width="{W}" height="{H}" viewBox="0 0 {W} {H}" role="img" aria-labelledby="t d">
  <title id="t">Entheo Community</title>
  <desc id="d">{desc}</desc>
  <style>{style}</style>
  <defs>
    <linearGradient id="ground" x1="0" y1="0" x2="1" y2="1"><stop offset="0" stop-color="{th["g0"]}"/><stop offset="1" stop-color="{th["g1"]}"/></linearGradient>
    <radialGradient id="warm"><stop offset="0" stop-color="{th["glow"]}" stop-opacity="{th["glow_o"]}"/><stop offset="1" stop-color="{th["glow"]}" stop-opacity="0"/></radialGradient>
    <clipPath id="frame"><rect width="{W}" height="{H}" rx="18"/></clipPath>
    <image id="mk" x="{IMG_X:.2f}" y="{IMG_Y:.2f}" width="{S:.2f}" height="{S:.2f}" href="data:{mark_type};base64,{mark_b64}"/>
    {chr(10).join("    " + d for d in defs).strip()}
  </defs>
  <g clip-path="url(#frame)">
    <!-- an opaque ground: the same picture on light and dark pages -->
    <rect width="{W}" height="{H}" fill="url(#ground)"/>
    <circle class="glow" cx="{CX:.1f}" cy="{CY:.1f}" r="{R * 1.75:.1f}" fill="url(#warm)"/>
    <g class="loose">
      {"".join(shade_layer)}
      {"".join(piece_layer)}
    </g>
    <use class="whole" href="#mk"/>
    <circle class="ring" cx="{CX:.1f}" cy="{CY:.1f}" r="{R + 3:.1f}" fill="none" stroke="{th["ring"]}" stroke-width="3"/>
    {words}
    {rail}
  </g>
</svg>
"""
    return svg


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--mark", required=True)
    ap.add_argument("--cairo", required=True)
    ap.add_argument("--nunito", required=True)
    ap.add_argument("--theme", choices=sorted(THEMES), required=True)
    ap.add_argument("--out", required=True)
    a = ap.parse_args()
    mark = pathlib.Path(a.mark)
    mtype = "image/webp" if mark.suffix == ".webp" else "image/png"
    b64 = lambda p: base64.b64encode(pathlib.Path(p).read_bytes()).decode()
    svg = build(b64(mark), mtype, b64(a.cairo), b64(a.nunito), a.theme)
    pathlib.Path(a.out).write_text(svg, encoding="utf-8")
    print(f"{a.out}: {len(svg.encode()) / 1024:.1f} KB")


if __name__ == "__main__":
    main()
