#!/usr/bin/env python3
"""Build the Appz4Fun design-system assets from oxide/products.json.

Generates, with no third-party dependencies:
  oxide/products.css            per-product accent themes ([data-product="..."])
  assets/glyphs/<id>.svg        hex product marks (light accent, used as favicons)
  assets/glyphs/<id>-dark.svg   hex product marks for dark backgrounds
  assets/cards/<id>-<theme>.svg large (flagship) or small README badge cards
  assets/wordmark-<theme>.svg   the Appz4Fun wordmark
  README.md                     this repo's README
  profile/README.md             the org profile README (copy into Appz4Fun/.github)
  index.html, design-system.html  the website

It also fails if any accent misses WCAG AA contrast. Run: python3 tools/build.py
"""
import json
import sys

sys.path.insert(0, str(__import__("pathlib").Path(__file__).resolve().parent))
import pages  # noqa: E402
from html import escape
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
SITE = "https://appz4fun.xbmc4lyfe.com"

THEMES = {
    "light": {"paper": "#f7f4ef", "surface": "#ffffff", "sunken": "#f0eae2", "ink": "#1c1916",
              "muted": "#5c534b", "line": "#e4dcd2", "patina": "#1d6f60", "on": "#ffffff"},
    "dark": {"paper": "#12100e", "surface": "#1b1714", "sunken": "#1e1915", "ink": "#f1eae2",
             "muted": "#b3a79b", "line": "#352e28", "patina": "#6cc9b4", "on": "#12100e"},
}
SANS = "system-ui,-apple-system,'Segoe UI',Roboto,'Helvetica Neue',Arial,sans-serif"
MONO = "ui-monospace,SFMono-Regular,'JetBrains Mono',Menlo,Consolas,monospace"
HEX = "M32 3.5 56.7 17.75v28.5L32 60.5 7.3 46.25v-28.5Z"


# ----------------------------------------------------------------- color

def rgb(h):
    h = h.lstrip("#")
    return tuple(int(h[i:i + 2], 16) for i in (0, 2, 4))


def to_hex(c):
    return "#" + "".join(f"{round(v):02x}" for v in c)


def mix(a, b, t):
    """t of color a over color b."""
    return to_hex(tuple(x * t + y * (1 - t) for x, y in zip(rgb(a), rgb(b))))


def lum(h):
    def ch(v):
        v /= 255
        return v / 12.92 if v <= 0.03928 else ((v + 0.055) / 1.055) ** 2.4
    r, g, b = (ch(v) for v in rgb(h))
    return 0.2126 * r + 0.7152 * g + 0.0722 * b


def contrast(a, b):
    la, lb = sorted((lum(a), lum(b)), reverse=True)
    return (la + 0.05) / (lb + 0.05)


def soft(accent, theme):
    return mix(accent, THEMES["light"]["surface"], 0.12) if theme == "light" \
        else mix(accent, THEMES["dark"]["paper"], 0.2)


def check(entries):
    problems, rows = [], []
    for e in entries:
        for theme in ("light", "dark"):
            t, a = THEMES[theme], e[theme]
            pairs = {"paper": t["paper"], "surface": t["surface"], "soft": soft(a, theme)}
            ratios = {k: contrast(a, v) for k, v in pairs.items()}
            ratios["on-accent"] = contrast(t["on"], a)
            for k, r in ratios.items():
                if r < 4.5:
                    problems.append(f"{e['id']} {theme}: {k} {r:.2f}:1")
            rows.append((e["id"], theme, ratios))
    return problems, rows


# ----------------------------------------------------------------- svg

def glyph_svg(e, theme, size=64):
    a, fg = e[theme], THEMES[theme]["on"]
    return (f"<svg xmlns='http://www.w3.org/2000/svg' viewBox='0 0 64 64' width='{size}' height='{size}'>"
            f"<path d='{HEX}' fill='{a}'/>{e['glyph'].format(fg=fg)}</svg>\n")


def mark(e, theme, x, y, size):
    a, fg = e[theme], THEMES[theme]["on"]
    s = size / 64
    return (f"<g transform='translate({x} {y}) scale({s:.4f})'><path d='{HEX}' fill='{a}'/>"
            f"{e['glyph'].format(fg=fg)}</g>")


def text(x, y, s, size, fill, weight=400, family=SANS, anchor="start", spacing=None):
    ls = f" letter-spacing='{spacing}'" if spacing is not None else ""
    return (f"<text x='{x}' y='{y}' font-family=\"{family}\" font-size='{size}' font-weight='{weight}' "
            f"fill='{fill}' text-anchor='{anchor}'{ls}>{escape(s)}</text>")


def large_card(p, theme):
    t, a = THEMES[theme], p[theme]
    w, h = 840, 200
    facts = []
    x = 236
    for f in p["facts"]:
        facts.append(text(x, 166, "✓", 13, t["patina"], 700, MONO))
        facts.append(text(x + 16, 166, f, 13, t["muted"], 400, MONO))
        x += 16 + len(f) * 7.9 + 22
    cta = f"{p['cta']} →"
    cw = 30 + len(cta) * 9
    return "".join([
        f"<svg xmlns='http://www.w3.org/2000/svg' width='{w}' height='{h}' viewBox='0 0 {w} {h}' role='img' "
        f"aria-label='{escape(p['name'])}: {escape(p['tagline'])}'>",
        f"<title>{escape(p['name'])}: {escape(p['tagline'])}</title>",
        f"<rect x='.5' y='.5' width='{w - 1}' height='{h - 1}' rx='14' fill='{t['surface']}' stroke='{t['line']}'/>",
        f"<path d='M14.5 .5H204v{h - 1}H14.5A14 14 0 0 1 .5 {h - 14.5}V14.5A14 14 0 0 1 14.5 .5Z' fill='{soft(a, theme)}'/>",
        f"<path d='M204 .5v{h - 1}' stroke='{t['line']}'/>",
        mark(p, theme, 46, 44, 112),
        text(236, 52, p["eyebrow"].upper(), 12.5, a, 600, MONO, spacing=1.6),
        text(236, 96, p["name"], 34, t["ink"], 700, spacing=-0.8),
        text(236, 128, p["tagline"], 17, t["muted"]),
        *facts,
        f"<rect x='{w - 24 - cw}' y='24' width='{cw}' height='38' rx='8' fill='{a}'/>",
        text(w - 24 - cw / 2, 48.5, cta, 15, t["on"], 650, anchor="middle"),
        "</svg>\n",
    ])


def small_card(p, theme):
    t, a = THEMES[theme], p[theme]
    w, h = 410, 104
    lang = p["lang"].upper()
    lw = 16 + len(lang) * 7.2
    return "".join([
        f"<svg xmlns='http://www.w3.org/2000/svg' width='{w}' height='{h}' viewBox='0 0 {w} {h}' role='img' "
        f"aria-label='{escape(p['name'])}: {escape(p['tagline'])}'>",
        f"<title>{escape(p['name'])}: {escape(p['tagline'])}</title>",
        f"<rect x='.5' y='.5' width='{w - 1}' height='{h - 1}' rx='12' fill='{t['surface']}' stroke='{t['line']}'/>",
        f"<clipPath id='c'><rect x='.5' y='.5' width='{w - 1}' height='{h - 1}' rx='12'/></clipPath>",
        f"<rect x='0' y='0' width='6' height='{h}' fill='{a}' clip-path='url(#c)'/>",
        mark(p, theme, 22, 22, 60),
        text(98, 47, p["name"], 19, t["ink"], 700, spacing=-0.3),
        text(98, 72, p["tagline"], 13.5, t["muted"]),
        f"<rect x='{w - 18 - lw}' y='16' width='{lw}' height='20' rx='10' fill='none' stroke='{t['line']}'/>",
        text(w - 18 - lw / 2, 30, lang, 10.5, a, 600, MONO, "middle", 0.8),
        "</svg>\n",
    ])


def wordmark(org, theme):
    t = THEMES[theme]
    return "".join([
        "<svg xmlns='http://www.w3.org/2000/svg' width='520' height='96' viewBox='0 0 520 96' role='img' aria-label='Appz4Fun'>",
        "<title>Appz4Fun</title>",
        mark(org, theme, 4, 8, 80),
        f"<text x='104' y='66' font-family=\"{SANS}\" font-size='54' font-weight='750' letter-spacing='-2' fill='{t['ink']}'>"
        f"Appz<tspan fill='{org[theme]}'>4</tspan>Fun</text>",
        "</svg>\n",
    ])


# ----------------------------------------------------------------- css

def products_css(entries):
    out = ["/* Generated by tools/build.py from oxide/products.json. Do not edit by hand.\n",
           " * Set data-product on <html> (or any element) to switch the accent. */\n\n"]
    for e in entries:
        L, D = e["light"], e["dark"]
        lt = f"--accent: {L}; --accent-soft: {soft(L, 'light')};"
        dk = f"--accent: {D}; --accent-soft: {soft(D, 'dark')};"
        if e["id"] == "appz4fun":
            out.append(f":root {{ {lt} }}\n")
            out.append(f'@media (prefers-color-scheme: dark) {{ :root:not([data-theme="light"]) {{ {dk} }} }}\n')
            out.append(f':root[data-theme="dark"] {{ {dk} }}\n\n')
            continue
        a = f'[data-product="{e["id"]}"]'
        out.append(f"{a} {{ {lt} }}\n")
        out.append(f'@media (prefers-color-scheme: dark) {{ :root:not([data-theme="light"]){a}, '
                   f':root:not([data-theme="light"]) {a} {{ {dk} }} }}\n')
        out.append(f':root[data-theme="dark"]{a}, :root[data-theme="dark"] {a} {{ {dk} }}\n\n')
    return "".join(out)


# ----------------------------------------------------------------- readme

def card_html(p, base, width):
    kind = "lg" if p.get("flagship") else "sm"
    return (f'<a href="{p["href"]}"><picture>'
            f'<source media="(prefers-color-scheme: dark)" srcset="{base}/assets/cards/{p["id"]}-dark.svg">'
            f'<img src="{base}/assets/cards/{p["id"]}-light.svg" width="{width}" '
            f'alt="{escape(p["name"])}: {escape(p["tagline"])}"></picture></a>')


def readme(data, base, profile):
    org, products = data["org"], data["products"]
    flag = [p for p in products if p.get("flagship")]
    rest = [p for p in products if not p.get("flagship")]
    lines = [
        '<p align="center">',
        f'  <picture><source media="(prefers-color-scheme: dark)" srcset="{base}/assets/wordmark-dark.svg">'
        f'<img src="{base}/assets/wordmark-light.svg" width="420" alt="Appz4Fun"></picture>',
        "</p>",
        "",
        f'<p align="center"><b>{escape(org["tagline"])}</b></p>',
        "",
        '<p align="center">',
        f'  <a href="{SITE}/"><img alt="Website" src="https://img.shields.io/badge/website-appz4fun.xbmc4lyfe.com-a8400f?style=flat-square"></a>',
        f'  <a href="{SITE}/design-system.html"><img alt="Design system: Oxide" src="https://img.shields.io/badge/design%20system-Oxide-1d6f60?style=flat-square"></a>',
        '  <a href="https://github.com/Appz4Fun"><img alt="GitHub org" src="https://img.shields.io/badge/github-Appz4Fun-3d5a73?style=flat-square&logo=github"></a>',
        "</p>",
        "",
        "Appz4Fun makes the tools behind a self-hosted home-media setup: a Usenet downloader and indexer,",
        "Kodi add-ons that stream straight from Usenet, and the small utilities that keep it all healthy.",
        "Most of it is written in Rust, all of it is open source, and every project shares one look: **Oxide**.",
        "",
        "## Flagship projects",
        "",
    ]
    for p in flag:
        lines += ['<p align="center">', "  " + card_html(p, base, "100%"), "</p>", ""]
        lines += [f'<p align="center"><a href="{p["href"]}">{p["cta"]}</a> · '
                  f'<a href="https://github.com/{p["repo"]}">Source</a> · '
                  f'<a href="https://github.com/{p["repo"]}/releases">Releases</a></p>', ""]
    lines += ["## More tools", ""]
    for i in range(0, len(rest), 2):
        pair = rest[i:i + 2]
        lines += ['<p align="center">', "  " + "\n  ".join(card_html(p, base, "49%") for p in pair), "</p>", ""]
    lines += [
        "## Design system",
        "",
        f"Every Appz4Fun site, README and interface uses **[Oxide]({SITE}/design-system.html)**: warm paper and",
        "cast-iron ink, one accent per screen, monospace labels, and a hexagon mark for every product. Each",
        "product has its own metal accent, and every text color passes WCAG AA in light and dark themes.",
        "",
    ]
    if not profile:
        lines += [
            "Use it on a product site:",
            "",
            "```html",
            f'<link rel="stylesheet" href="{SITE}/oxide/oxide.css">',
            '<html data-product="zipfast">  <!-- picks up the product\'s accent -->',
            "```",
            "",
            "Everything is generated from [`oxide/products.json`](oxide/products.json). After you change it, run",
            "`python3 tools/build.py`. That rebuilds the cards, glyphs, product CSS and both READMEs, and it fails",
            "if any color misses AA contrast. `profile/README.md` is the copy for the",
            "[Appz4Fun/.github](https://github.com/Appz4Fun/.github) org profile.",
            "",
        ]
    lines += [
        "| Product | Metal | Light | Dark |",
        "|---|---|---|---|",
        f"| Appz4Fun (org) | {org['metal']} | `{org['light']}` | `{org['dark']}` |",
    ]
    for p in products:
        lines.append(f"| [{p['name']}]({p['href']}) | {p['metal']} | `{p['light']}` | `{p['dark']}` |")
    lines += ["", "<sub>Cards and colors are generated from one registry, so they stay in sync across every project.</sub>", ""]
    return "\n".join(lines)


# ----------------------------------------------------------------- main

def main():
    data = json.loads((ROOT / "oxide/products.json").read_text())
    org, products = data["org"], data["products"]
    entries = [org] + products
    problems, rows = check(entries)
    for pid, theme, r in rows:
        print(f"{pid:15} {theme:5} " + "  ".join(f"{k} {v:4.1f}" for k, v in r.items()))
    if problems:
        print("\nContrast failures:\n  " + "\n  ".join(problems), file=sys.stderr)
        sys.exit(1)

    (ROOT / "assets/glyphs").mkdir(parents=True, exist_ok=True)
    (ROOT / "assets/cards").mkdir(parents=True, exist_ok=True)
    for e in entries:
        (ROOT / f"assets/glyphs/{e['id']}.svg").write_text(glyph_svg(e, "light"))
        (ROOT / f"assets/glyphs/{e['id']}-dark.svg").write_text(glyph_svg(e, "dark"))
    for p in products:
        for theme in THEMES:
            svg = large_card(p, theme) if p.get("flagship") else small_card(p, theme)
            (ROOT / f"assets/cards/{p['id']}-{theme}.svg").write_text(svg)
    for theme in THEMES:
        (ROOT / f"assets/wordmark-{theme}.svg").write_text(wordmark(org, theme))
    (ROOT / "favicon.svg").write_text(glyph_svg(org, "light"))
    (ROOT / "oxide/products.css").write_text(products_css(entries))
    (ROOT / "README.md").write_text(readme(data, ".", profile=False))
    (ROOT / "profile").mkdir(exist_ok=True)
    (ROOT / "profile/README.md").write_text(readme(data, SITE, profile=True))
    (ROOT / "index.html").write_text(pages.index(data))
    (ROOT / "design-system.html").write_text(pages.design_system(data, rows))
    print(f"\nBuilt {len(products)} products. All accents pass AA.")


if __name__ == "__main__":
    main()
