"""Draws the profile and Virtual Air banners, dark and light. Run: python3 assets/make_banner.py"""
import random
from pathlib import Path

LINE = "Hi, I'm Kyle. Sciencing a brighter future through data, one late night at a time."
FONT = "ui-monospace, 'JetBrains Mono', 'SF Mono', Menlo, Consolas, 'DejaVu Sans Mono', monospace"
W, H, X, Y, SIZE = 1200, 320, 480, 186, 76
HALF = SIZE * 0.3  # half a monospace letter
# Catppuccin Mocha and Latte
THEMES = {
    "dark": dict(bg="#1e1e2e", text="#cdd6f4", red="#f38ba8", dim="#a6adc8", line="#45475a", star="#b4befe", warn="#f9e2af"),
    "light": dict(bg="#eff1f5", text="#4c4f69", red="#d20f39", dim="#6c6f85", line="#bcc0cc", star="#7287fd", warn="#df8e1d"),
}


def pivot(word):
    n = len(word.rstrip(".,"))
    return 0 if n < 2 or "'" in word else 1 if n < 6 else 2


def beat(word):
    return 2.4 if word == "time." else 1.1 if word[-1] == "." else 0.7 if word[-1] == "," else 0.45


def word_svg(word, cls):
    p = pivot(word)
    parts = [(X - HALF, "end", "t", word[:p]), (X, "middle", "r", word[p]), (X + HALF, "start", "t", word[p + 1:])]
    body = "".join(f'<text x="{x:g}" y="{Y}" text-anchor="{a}" class="{c}">{s}</text>' for x, a, c, s in parts if s)
    return f'<g class="{cls}">{body}</g>'


def banner(c):
    words = LINE.split()
    total = sum(map(beat, words))
    css, groups, t = [], [], 0.0
    for i, w in enumerate(words):
        a, b = 100 * t / total, 100 * (t + beat(w)) / total
        t += beat(w)
        frames = f"{a:.3f}%{{opacity:1}}" + (f"{b:.3f}%{{opacity:0}}" if b < 99.99 else "")
        if a > 0:
            frames = "0%{opacity:0}" + frames
        css.append(f"@keyframes k{i}{{{frames}100%{{opacity:{int(b > 99.99)}}}}}"
                   f".w{i}{{opacity:0;animation:k{i} {total:.2f}s step-end infinite}}")
        groups.append(word_svg(w, f"w{i}"))
    rng = random.Random(7)
    spots = [(rng.randint(20, W - 20), rng.randint(14, H - 14)) for _ in range(110)]
    # Keep stars off the words, where they look like stray full stops
    spots = [(x, y) for x, y in spots if not (185 < x < 1015 and 84 < y < 276)]
    stars = "".join(
        f'<circle cx="{x}" cy="{y}" r="{rng.choice([1, 1.4, 2])}" '
        f'opacity="{rng.choice([.25, .4, .6])}"/>' for x, y in spots)
    return f'''<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {W} {H}" role="img" aria-label="{LINE}">
<style>
text{{font-family:{FONT}}}
.t,.r{{font-size:{SIZE}px;font-weight:600}} .t{{fill:{c["text"]}}} .r{{fill:{c["red"]}}}
.s{{font-size:20px;fill:{c["dim"]}}}
.still{{display:none}}
.fall{{animation:fall {total:.2f}s linear infinite}}
@keyframes fall{{0%,70%{{transform:translate(0,0);opacity:0}}72%{{opacity:1}}82%,100%{{transform:translate(-330px,190px);opacity:0}}}}
{"".join(css)}
@media (prefers-reduced-motion:reduce){{.moving,.fall{{display:none}}.still{{display:inline}}}}
</style>
<defs><linearGradient id="g" x1="0" y1="1" x2="1" y2="0"><stop stop-color="{c["star"]}"/><stop offset="1" stop-color="{c["star"]}" stop-opacity="0"/></linearGradient></defs>
<rect width="{W}" height="{H}" rx="18" fill="{c["bg"]}"/>
<g fill="{c["star"]}">{stars}</g>
<g class="fall"><path d="M1040 50L1130 -2" stroke="url(#g)" stroke-width="3" stroke-linecap="round"/><circle cx="1040" cy="50" r="4" fill="{c["star"]}"/></g>
<path d="M200 96H1000M200 224H1000M{X} 96v14M{X} 224v-14" stroke="{c["line"]}" stroke-width="2" fill="none"/>
<g class="moving">{"".join(groups)}</g>
{word_svg("Kyle.", "still")}
<text x="200" y="262" class="s">Business Associate by day, developer after hours</text>
</svg>
'''


def wip(c):
    """Virtual Air's two editions, drifting on the wind between hazard tape."""
    label = "Virtual Air Forever and Virtual Air Classic: work in progress"
    winds = "".join(
        f'<path class="wind" style="animation-duration:{d}s;animation-delay:-{d * o:g}s" d="M0 {y}q40 -14 80 0t80 0t80 0" '
        f'stroke="{c["star"]}" stroke-width="2" stroke-linecap="round" fill="none" opacity=".35"/>'
        for y, d, o in [(44, 11, .1), (68, 15, .6), (188, 9, .4), (206, 13, .85)])
    tape = "".join(
        f'<g clip-path="url(#{i})"><rect y="{y}" width="{W}" height="18" fill="{c["line"]}"/>'
        f'<path class="tape" d="{"".join(f"M{x} {y + 18}l18 -18h18l-18 18z" for x in range(-72, W + 36, 36))}" fill="{c["warn"]}"/></g>'
        for i, y in (("top", 0), ("end", 222)))
    names = "".join(
        f'<text x="{x}" y="112" text-anchor="middle" class="s">Virtual Air</text>'
        f'<text x="{x}" y="166" text-anchor="middle" class="n" fill="{colour}">{name}</text>'
        for x, name, colour in ((300, "Forever", c["star"]), (900, "Classic", c["red"])))
    return f'''<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {W} 240" role="img" aria-label="{label}">
<style>
text{{font-family:{FONT}}}
.n{{font-size:60px;font-weight:600}} .s{{font-size:20px;fill:{c["dim"]}}}
.p{{font-size:26px;font-weight:600;fill:{c["bg"]}}}
.wind{{animation:wind linear infinite}} .tape{{animation:tape 2s linear infinite}}
@keyframes wind{{from{{transform:translateX(-260px)}}to{{transform:translateX({W + 20}px)}}}}
@keyframes tape{{to{{transform:translateX(36px)}}}}
@media (prefers-reduced-motion:reduce){{.wind,.tape{{animation:none}}}}
</style>
<defs><clipPath id="all"><rect width="{W}" height="240" rx="18"/></clipPath><clipPath id="top"><rect width="{W}" height="18"/></clipPath><clipPath id="end"><rect y="222" width="{W}" height="18"/></clipPath></defs>
<g clip-path="url(#all)"><rect width="{W}" height="240" fill="{c["bg"]}"/>{winds}{tape}</g>
{names}
<rect x="555" y="98" width="90" height="46" rx="23" fill="{c["warn"]}"/><text x="600" y="130" text-anchor="middle" class="p">WIP</text>
</svg>
'''


for name, colours in THEMES.items():
    Path(__file__).with_name(f"banner-{name}.svg").write_text(banner(colours))
    Path(__file__).with_name(f"virtual-air-{name}.svg").write_text(wip(colours))
