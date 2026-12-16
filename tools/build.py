"""Draw the profile as SVG slices in assets/ and rebuild README.md.

Usage: python tools/build.py      (needs: pip install fonttools)
"""
import base64
import io
import json
import re
from datetime import date, timedelta
from functools import lru_cache
from html import escape
from pathlib import Path

from fontTools.subset import Options, Subsetter
from fontTools.ttLib import TTFont

import content as C

ROOT = Path(__file__).resolve().parents[1]
ASSETS, HERE = ROOT / "assets", Path(__file__).parent
WIDTH, RAIL = 840, 14

# bg: page, paper: cards, ink: text on paper, accent: green tabs and lines, mute: quiet text on the page,
# line: thin outlines that keep the green readable on the red page, wall/shade/roof/empty: the city (empty = a day without commits)
P = dict(bg="#8C1515", paper="#F4F4F4", ink="#2E2D29", accent="#175E54", mute="#DAD7CB", line="#F4F4F4",
         wall="#175E54", shade="#014240", roof="#F4F4F4", empty="#5E0C0C")
FONTS = {"stencil": "SairaStencilOne-Regular.ttf", "mono": "CourierPrime-Bold.ttf"}


@lru_cache
def face(name):
    return TTFont(HERE / "fonts" / FONTS[name], recalcTimestamp=False)


def measure(name, s, size, spacing=0):
    f = face(name)
    cmap, widths, upem = f.getBestCmap(), f["hmtx"], f["head"].unitsPerEm
    missing = [c for c in s if ord(c) not in cmap]
    if missing:
        raise SystemExit(f"{name} font has no glyph for {missing} in {s!r}")
    return sum(widths[cmap[ord(c)]][0] for c in s) * size / upem + spacing * len(s)


@lru_cache(maxsize=None)
def embedded(name, letters):
    f = TTFont(HERE / "fonts" / FONTS[name], recalcTimestamp=False)
    options = Options()
    options.flavor = "woff"
    subset = Subsetter(options)
    subset.populate(text=letters)
    subset.subset(f)
    buffer = io.BytesIO()
    f.save(buffer)
    return f"@font-face{{font-family:{name};src:url(data:font/woff;base64,{base64.b64encode(buffer.getvalue()).decode()})}}"


def t(x, y, s, size, fill=None, font="stencil", anchor="start", spacing=0, max_width=None, extra=""):
    """One line of text; shrinks to max_width when given."""
    if max_width:
        size = min(size, size * max_width / measure(font, s, size, spacing))
    measure(font, s, size)
    return (f'<text x="{x:g}" y="{y:g}" class="{font}" font-size="{size:.2f}" fill="{fill or P["ink"]}" '
            f'text-anchor="{anchor}" letter-spacing="{spacing}"{extra}>{escape(s, quote=False)}</text>')


def wrap(s, size, width, limit):
    lines = [""]
    for word in s.split():
        longer = f"{lines[-1]} {word}".strip()
        if measure("mono", longer, size) <= width:
            lines[-1] = longer
        else:
            lines.append(word)
    if len(lines) > limit:
        raise SystemExit(f"Text needs {len(lines)} lines but only {limit} fit: {s!r}")
    return lines


def rect(x, y, w, h, fill, extra=""):
    return f'<rect x="{x:g}" y="{y:g}" width="{w:g}" height="{h:g}" fill="{fill}"{extra}/>'


def page(name, h, body, w=WIDTH, offset=0, edge="", css=""):
    """Save one slice. offset is its x position on the page, so frame and grid line up across slices."""
    letters = {}
    for font, s in re.findall(r'class="(stencil|mono)[^"]*"[^>]*>([^<]*)</text>', body):
        s = s.replace("&lt;", "<").replace("&gt;", ">").replace("&amp;", "&")
        letters[font] = letters.get(font, "") + s
    fonts = "".join(embedded(f, "".join(sorted(set(s)))) for f, s in sorted(letters.items()))
    top, bottom = (RAIL if edge == "top" else -20), (h - RAIL if edge == "bottom" else h + 20)
    frame = "".join(
        f'<rect x="{RAIL + gap - offset}" y="{top + gap}" width="{WIDTH - 2 * (RAIL + gap)}" height="{bottom - top - 2 * gap}" '
        f'rx="{12 - gap}" fill="none" stroke="{P[color]}" stroke-width="{weight}"/>'
        for gap, weight, color in ((0, 7, "line"), (0, 5, "accent"), (8, 1, "line")))
    (ASSETS / f"{name}.svg").write_text(f"""<svg xmlns="http://www.w3.org/2000/svg" width="{w}" height="{h}" viewBox="0 0 {w} {h}">
<style>{fonts}.stencil{{font-family:stencil}}.mono{{font-family:mono}}{css}</style>
<defs><pattern id="g" x="{-offset % 20}" width="20" height="20" patternUnits="userSpaceOnUse"><path d="M0 10.5H20M10.5 0V20" stroke="{P['line']}" stroke-opacity=".06" fill="none"/></pattern>
<pattern id="h" width="8" height="8" patternUnits="userSpaceOnUse" patternTransform="rotate(45)"><path d="M0 0V8" stroke="{P['accent']}" stroke-width="3" opacity=".28"/></pattern></defs>
{rect(0, 0, w, h, P['bg'])}{rect(0, 0, w, h, 'url(#g)')}{frame}
{body}
</svg>
""", encoding="utf-8", newline="\n")


def label(y, title, sub=""):
    """White section label with an accent tab and a hatched end."""
    w = max(measure("stencil", title, 23, 2), measure("mono", sub, 13) if sub else 0) + 100
    h = 58 if sub else 42
    return (rect(40, y, w, h, P["paper"]) + rect(40 + w - 56, y, 56, h, "url(#h)") + rect(40, y, 8, h, P["accent"])
            + t(62, y + 30, title, 23, spacing=2) + (t(62, y + 49, sub, 13, font="mono") if sub else ""))


def header():
    size, spacing = 30, 3
    total = measure("stencil", C.HEADLINE, size, spacing)
    x, letters = (WIDTH - total) / 2, ""
    for i, c in enumerate(C.HEADLINE):
        if c != " ":
            letters += t(round(x, 1), 66, c, size, P["paper"], extra=f' style="animation:show .01s {0.4 + i * 0.09:.2f}s both"')
        x += measure("stencil", c, size, spacing)
    cursor = rect(round(x + 4, 1), 42, 4, 28, P["line"], ' class="cursor"')
    bx, by, bw, bh = 170, 116, 500, 190  # ID badge on a lanyard
    mid = WIDTH / 2
    badge = ("".join(f'<path d="M{mid - 70} 78L{mid - 6} {by - 6}M{mid + 70} 78L{mid + 6} {by - 6}" stroke="{P[color]}" stroke-width="{weight}"/>'
                     for color, weight in (("line", 12), ("accent", 9)))
             + rect(bx - 6, by - 6, bw + 12, bh + 12, P["paper"], ' rx="20" opacity=".14"') + rect(bx, by, bw, bh, P["paper"], ' rx="16"')
             + rect(bx, by + 30, bw, 6, P["accent"]) + rect(mid - 34, by + 11, 68, 10, P["bg"], ' rx="5"')
             + rect(bx + 24, by + 56, 104, 112, P["wall"], ' rx="6"')
             + f'<path d="M{bx + 60} {by + 92}l-20 20 20 20M{bx + 92} {by + 92}l20 20-20 20M{bx + 82} {by + 86}l-12 52" fill="none" stroke="{P["paper"]}" stroke-width="6" stroke-linecap="round" stroke-linejoin="round"/>')
    tx = bx + 152
    badge += t(tx, by + 86, C.NAME, 38, spacing=1, max_width=320)
    for i, line in enumerate(C.BADGE):
        badge += t(tx, by + 114 + i * 25, line, 17, P["accent"] if i == 0 else P["ink"], max_width=325)
    css = "@keyframes show{from{opacity:0}}.cursor{animation:blink 1s steps(1,end) infinite}@keyframes blink{50%{opacity:0}}"
    page("header", 340, letters + cursor + badge, edge="top", css=css)


def links():
    cell = WIDTH // len(C.LINKS)
    for i, (name, text, _) in enumerate(C.LINKS):
        bw = 168
        x = 40 + i * (WIDTH - 80 - bw) / (len(C.LINKS) - 1) - i * cell
        page(name, 80, rect(x, 18, bw, 42, P["paper"], ' rx="4"') + rect(x, 18, 7, 42, P["accent"], ' rx="2"')
             + t(x + bw / 2 + 3, 45, text, 17, anchor="middle", spacing=1, max_width=bw - 30), w=cell, offset=i * cell)


def situation():
    page("situation", 160, label(16, "SITUATION") + t(40, 100, C.TITLE_LINE, 20, P["paper"], max_width=760)
         + t(40, 130, C.BIO, 17, P["mute"], "mono", max_width=760))


def school():
    body = label(12, *C.SCHOOL)
    for i, (value, text) in enumerate(C.SCHOOL_CARDS):
        x = 40 + i * 260
        body += (rect(x, 92, 240, 84, P["paper"]) + rect(x + 184, 92, 56, 84, "url(#h)") + rect(x, 92, 240, 5, P["accent"])
                 + t(x + 20, 138, value, 34) + t(x + 20, 162, text, 14, font="mono"))
    page("school", 260, body + t(40, 214, C.SCHOOL_LINE, 19, P["paper"], max_width=760) + t(40, 240, C.SCHOOL_SUB, 16, P["mute"], "mono"))


def record(total):
    body = label(16, "BUILD RECORD")
    for i in range(4):  # one slanted mark per app
        body += f'<path d="M{44 + i * 24} 126l20-42h12l-20 42z" fill="{P["accent"]}" stroke="{P["line"]}" stroke-width="1.5"/>'
    body += t(164, 104, C.RECORD_TITLE[0], 21, P["paper"], spacing=1) + t(164, 126, C.RECORD_TITLE[1], 15, P["mute"], "mono")
    step = 760 / len(C.RECORD)
    for i, (value, one, two) in enumerate(C.RECORD):
        x, mid = 40 + i * step, 40 + (i + 0.5) * step
        # engineering dimension line above each figure
        body += (f'<path d="M{x + 12:g} 158v16M{x + step - 12:g} 158v16M{x + 12:g} 166H{x + step - 12:g}" stroke="{P["mute"]}" stroke-width="2"/>'
                 f'<path d="M{x + 12:g} 166l10-5v10zM{x + step - 12:g} 166l-10-5v10z" fill="{P["mute"]}"/>')
        body += t(mid, 210, value or f"{total:,}", 32, P["paper"], anchor="middle")
        body += t(mid, 232, one, 14, P["mute"], "mono", "middle") + (t(mid, 248, two, 14, P["mute"], "mono", "middle") if two else "")
    page("record", 270, body)


def city(days):
    """Isometric city: one lot per day, taller buildings for days with more commits."""
    last = date.fromisoformat(max(days))
    first = date.fromisoformat(min(days))
    first -= timedelta(days=first.weekday())
    weeks = (last - first).days // 7 + 1
    hw = 760 / (weeks + 7)
    hh, tallest, peak = hw / 2, 130, max(days.values())
    busy = sorted(days.values())[int(len(days) * 0.9)]
    top_y, height = 190, round((190 + (weeks + 7) * hh + 40) / 20) * 20
    lots, towers = "", ""
    cells = [(w, d) for w in range(weeks) for d in range(7) if first + timedelta(weeks=w, days=d) <= last]
    for w, d in sorted(cells, key=lambda c: (c[0] + c[1], c[0])):
        n = days.get((first + timedelta(weeks=w, days=d)).isoformat(), 0)
        cx, cy = 40 + (w + 7 - d) * hw, top_y + (w + d + 1) * hh
        a, b = hw * 0.82, hh * 0.82
        if not n:
            lots += f"M{cx:.1f} {cy - b:.1f}l{a:.1f} {b:.1f}l{-a:.1f} {b:.1f}l{-a:.1f} {-b:.1f}z"
            continue
        h = 10 + (tallest - 10) * (n / peak) ** 0.6
        roof = P["accent"] if n >= busy else P["roof"]
        towers += (f'<path d="M{cx - a:.1f} {cy:.1f}v{-h:.1f}l{a:.1f} {b:.1f}v{h:.1f}z" fill="{P["wall"]}"/>'
                   f'<path d="M{cx + a:.1f} {cy:.1f}v{-h:.1f}l{-a:.1f} {b:.1f}v{h:.1f}z" fill="{P["shade"]}"/>'
                   f'<path d="M{cx:.1f} {cy - b - h:.1f}l{a:.1f} {b:.1f}l{-a:.1f} {b:.1f}l{-a:.1f} {-b:.1f}z" fill="{roof}" stroke="{P["line"]}" stroke-width=".8"/>')
        for k in range(int((h - 8) // 12)):  # windows
            towers += rect(round(cx - a * 0.6, 1), round(cy + b * 0.4 - 12 - k * 12, 1), 3, 4, P["roof"], ' opacity=".75"')
    total = sum(days.values())
    body = label(16, "BUILD LOG", f"Last {weeks} weeks · {total:,} commits in four project repos · flat lot = no commits")
    page("city", height, body + f'<path d="{lots}" fill="{P["empty"]}" stroke="{P["mute"]}" stroke-opacity=".9" stroke-width="1.2"/>' + towers)
    return f"Build log: {total:,} commits over the last {weeks} weeks, drawn as a city"


def projects():
    for s, (title, sub, cards) in enumerate(C.PROJECTS, 1):
        page(f"project-{s}", 88, label(16, title, sub))
        for i, (name, text, foot, _) in enumerate(cards):
            left = i % 2 == 0
            x, w = (40, 370) if left else (10, 370)
            body = (rect(x, 8, w, 148, P["paper"]) + rect(x + w - 44, 8, 44, 148, "url(#h)") + rect(x, 8, w, 6, P["accent"])
                    + t(x + 20, 44, name, 21, spacing=1, max_width=w - 70))
            for k, line in enumerate(wrap(text, 14, w - 76, 4)):
                body += t(x + 20, 66 + k * 17, line, 14, font="mono")
            body += rect(x + 20, 131, w - 76, 1, P["mute"]) + t(x + 20, 148, foot, 13, P["accent"], "mono", max_width=w - 76)
            page(f"project-{s}-{i + 1}", 172, body, w=420, offset=0 if left else 420)


def stack():
    rows, y = "", 112
    for name, items in C.STACK:
        rows += t(66, y, name, 15, P["accent"], spacing=1)
        for line in wrap(items, 15, 520, 3):
            rows += t(190, y, line, 15, font="mono")
            y += 21
        y += 9
    box = y - 84 + 2
    page("stack", y + 28, label(16, "TECH STACK") + rect(40, 80, 760, box, P["paper"]) + rect(740, 80, 60, box, "url(#h)")
         + rect(40, 80, 6, box, P["accent"]) + rows)


def highlights():
    body = label(16, "HIGHLIGHTS")
    for i, line in enumerate(C.HIGHLIGHTS):
        y = 100 + i * 30
        body += f'<path d="M44 {y - 12}l12 7-12 7z" fill="{P["accent"]}" stroke="{P["line"]}" stroke-width="1.5"/>' + t(70, y, line, 17, P["paper"], "mono", max_width=730)
    page("highlights", 100 + len(C.HIGHLIGHTS) * 30, body)


def footer():
    page("footer", 150, f'<path d="M54 30H786" stroke="{P["mute"]}" stroke-width="2"/>'
         + t(420, 72, C.MOTTO, 19, P["mute"], "mono", "middle") + t(420, 112, C.SIGN_OFF, 28, P["paper"], anchor="middle", spacing=4), edge="bottom")


def readme(city_text, total):
    def img(name, alt, width="100%", url=""):
        tag = f'<img src="./assets/{name}.svg" alt="{escape(alt)}" width="{width}" align="top">'
        return f'<a href="{url}">{tag}</a>' if url else tag

    share = f"{100 / len(C.LINKS):g}%"
    lines = ['<div align="center">', img("header", f"{C.NAME.title()}: {', '.join(C.BADGE)}"),
             "".join(img(n, text, share, url) for n, text, url in C.LINKS),
             img("situation", f"{C.TITLE_LINE}. {C.BIO}"),
             img("school", f"{C.SCHOOL[0]}. {C.SCHOOL[1]}. {C.SCHOOL_LINE}"),
             img("record", "Build record: " + ", ".join(f"{v or f'{total:,}'} {a} {b}".strip() for v, a, b in C.RECORD)),
             img("city", city_text)]
    for s, (title, sub, cards) in enumerate(C.PROJECTS, 1):
        lines.append(img(f"project-{s}", f"{title}. {sub}"))
        pics = [img(f"project-{s}-{i + 1}", f"{n}: {d}", "50%", url) for i, (n, d, _, url) in enumerate(cards)]
        lines += ["".join(pics[i:i + 2]) for i in range(0, len(pics), 2)]
    lines += [img("stack", "Tech stack. " + "; ".join(f"{k}: {v}" for k, v in C.STACK)),
              img("highlights", "Highlights: " + "; ".join(C.HIGHLIGHTS)), img("footer", f"{C.MOTTO} {C.SIGN_OFF}"), "</div>"]
    (ROOT / "README.md").write_text("\n".join(lines) + "\n", encoding="utf-8", newline="\n")


def main():
    ASSETS.mkdir(exist_ok=True)
    for old in ASSETS.glob("*.svg"):
        old.unlink()
    days = json.loads((HERE / "commits.json").read_text(encoding="utf-8"))
    total = sum(days.values())
    header(), links(), situation(), school(), record(total)
    city_text = city(days)
    projects(), stack(), highlights(), footer()
    readme(city_text, total)
    print(f"{len(list(ASSETS.glob('*.svg')))} images, README.md written")


if __name__ == "__main__":
    main()
