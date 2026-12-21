"""Draws the two profile banners. Run: python3 assets/make_banner.py"""
import random
from pathlib import Path

LINE = "Hi, I'm Kyle. I build things after hours and name them after Greek myths."
FONT = "ui-monospace, 'JetBrains Mono', 'SF Mono', Menlo, Consolas, 'DejaVu Sans Mono', monospace"
W, H, X, Y, SIZE = 1200, 320, 480, 186, 76
HALF = SIZE * 0.3  # half a monospace letter
# Catppuccin Mocha and Latte
THEMES = {
    "dark": dict(bg="#1e1e2e", text="#cdd6f4", red="#f38ba8", dim="#a6adc8", line="#45475a", star="#b4befe"),
    "light": dict(bg="#eff1f5", text="#4c4f69", red="#d20f39", dim="#6c6f85", line="#bcc0cc", star="#7287fd"),
}


def pivot(word):
    n = len(word.rstrip(".,"))
    return 0 if n < 2 or "'" in word else 1 if n < 6 else 2


def beat(word):
    return 2.4 if word == "myths." else 1.1 if word[-1] == "." else 0.7 if word[-1] == "," else 0.45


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
<text x="200" y="262" class="s">data science, native Mac apps, questionable sleep</text>
</svg>
'''


for name, colours in THEMES.items():
    Path(__file__).with_name(f"banner-{name}.svg").write_text(banner(colours))
