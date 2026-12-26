"""HTML pages for appz4fun.github.io, generated from oxide/products.json."""
from html import escape

HEX = "M32 3.5 56.7 17.75v28.5L32 60.5 7.3 46.25v-28.5Z"

THEME_JS = """<script>try{var t=localStorage.getItem('theme');if(t==='light'||t==='dark')document.documentElement.dataset.theme=t}catch(e){}</script>"""
TOGGLE_JS = """<script>
document.querySelector('[data-theme-toggle]').addEventListener('click',function(){
  var r=document.documentElement,d=r.dataset.theme||(matchMedia('(prefers-color-scheme: dark)').matches?'dark':'light'),n=d==='dark'?'light':'dark';
  r.dataset.theme=n;try{localStorage.setItem('theme',n)}catch(e){}
});
</script>"""
SUN = ('<svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2" stroke-linecap="round" aria-hidden="true">'
       '<circle cx="12" cy="12" r="4.5"/><path d="M12 2.5v2M12 19.5v2M4.6 4.6l1.4 1.4M18 18l1.4 1.4M2.5 12h2M19.5 12h2M4.6 19.4 6 18M18 6l1.4-1.4"/></svg>')


def hexmark(e, cls="hex"):
    g = e["glyph"].format(fg="currentColor")
    return (f'<svg class="{cls}" viewBox="0 0 64 64" aria-hidden="true"><path class="shape" d="{HEX}"/>'
            f'<g class="glyph">{g}</g></svg>')


def head(title, desc):
    return f"""<!doctype html>
<html lang="en">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1">
<title>{escape(title)}</title>
<meta name="description" content="{escape(desc)}">
<meta name="color-scheme" content="light dark">
<meta name="theme-color" content="#f7f4ef" media="(prefers-color-scheme: light)">
<meta name="theme-color" content="#12100e" media="(prefers-color-scheme: dark)">
<meta property="og:title" content="{escape(title)}">
<meta property="og:description" content="{escape(desc)}">
<link rel="icon" href="favicon.svg" type="image/svg+xml">
<link rel="stylesheet" href="oxide/oxide.css">
{THEME_JS}
</head>
<body>
<a class="skip" href="#main">Skip to content</a>
"""


def masthead(org, current):
    def link(href, label, wide=False):
        cur = ' aria-current="page"' if href == current else ""
        cls = ' class="wide"' if wide else ""
        return f'<a href="{href}"{cur}{cls}>{label}</a>'
    return f"""<header class="masthead"><div class="wrap">
  <a class="brand" href="./" aria-label="Appz4Fun home">{hexmark(org)}<span>Appz<b>4</b>Fun</span></a>
  <span class="brand-tag">oxide · v1</span>
  <nav class="nav" aria-label="Site">
    {link("./#projects", "Projects", wide=True)}
    {link("design-system.html", "Design system")}
    {link("https://github.com/Appz4Fun", "GitHub", wide=True)}
    <button class="icon-button" type="button" data-theme-toggle aria-label="Switch between light and dark theme">{SUN}</button>
  </nav>
</div></header>
"""


def footer():
    return f"""<footer class="footer"><div class="wrap">
  <a href="https://github.com/Appz4Fun">github.com/Appz4Fun</a>
  <a href="design-system.html">Oxide design system</a>
  <a href="https://github.com/Appz4Fun/appz4fun.github.io">Source for this site</a>
  <span class="end">no trackers · no cookies · plain HTML</span>
</div></footer>
{TOGGLE_JS}
</body>
</html>
"""


def flagship(p):
    facts = "".join(f"<li>{escape(f)}</li>" for f in p["facts"])
    return f"""<div data-product="{p['id']}">
  <a class="flagship" href="{p['href']}">
    <span class="plate">{hexmark(p)}</span>
    <span class="body">
      <p class="eyebrow">{escape(p['eyebrow'])}</p>
      <h3>{escape(p['name'])}</h3>
      <p>{escape(p['tagline'])}</p>
      <ul class="facts">{facts}</ul>
    </span>
    <span class="go"><span>{escape(p['cta'])} &rarr;</span></span>
  </a>
  <p class="links"><a href="https://github.com/{p['repo']}">Source</a><a href="https://github.com/{p['repo']}/releases">Releases</a><a href="https://github.com/{p['repo']}/issues">Issues</a></p>
</div>"""


def tile(p):
    return f"""<a class="tile" data-product="{p['id']}" href="{p['href']}">
  {hexmark(p)}
  <span class="text"><h3>{escape(p['name'])}</h3><p>{escape(p['tagline'])}</p></span>
  <span class="lang">{escape(p['lang'])}</span>
</a>"""


def index(data):
    org, products = data["org"], data["products"]
    flag = [p for p in products if p.get("flagship")]
    rest = [p for p in products if not p.get("flagship")]
    rd = """<span class="v">  Fetched</span> RustyGet      <span class="m">every copy, one download</span>
<span class="v">  Indexed</span> Atlas         <span class="m">Newznab API · Rust</span>
<span class="v">  Checked</span> nzbcyclops    <span class="m">STAT on every article</span>
<span class="v">   Proved</span> FEL DV        <span class="m">1,100+ Profile 7 discs</span>
<span class="v"> Streamed</span> Backlot       <span class="m">Usenet → Kodi</span>
<span class="w"> Cached</span>   warmup-rs     <span class="m">no Kodi in the loop</span>
<span class="r">Delivered</span> Kodi Repo     <span class="m">stable · beta</span>"""
    return (head("Appz4Fun", org["tagline"]) + masthead(org, "./") + f"""<main id="main" class="wrap">
<section class="hero">
  <div>
    <p class="eyebrow">Usenet · Kodi · home media · Rust</p>
    <h1>Tools for the home&#8209;media stack,<br><span>built for fun.</span></h1>
    <p class="lede">Appz4Fun makes open-source tools for a self-hosted media setup: a Usenet downloader and indexer, Kodi add-ons that stream straight from Usenet, and the small utilities that keep it all healthy. Most of it is Rust.</p>
    <div class="actions">
      <a class="button primary" href="#projects">Browse projects</a>
      <a class="button" href="https://github.com/Appz4Fun">GitHub</a>
    </div>
    <ul class="facts"><li>{len(products)} projects</li><li>Open source</li><li>Light and dark</li><li>One design system</li></ul>
  </div>
  <figure class="readout" aria-label="Illustration: one title moving through the Appz4Fun tools">
    <figcaption>illustration · one title, start to finish</figcaption>
    <pre>{rd}</pre>
  </figure>
</section>

<section id="projects" class="section">
  <h2>Flagship projects</h2>
  <div class="flagships">
{chr(10).join(flagship(p) for p in flag)}
  </div>

  <h2>More tools</h2>
  <div class="grid">
{chr(10).join(tile(p) for p in rest)}
  </div>
</section>

<section class="section prose">
  <h2>One look across every project</h2>
  <p>Every Appz4Fun site, README and interface uses <a href="design-system.html">Oxide</a>: warm paper and cast-iron ink, one accent per screen, monospace labels, and a hexagon mark for every product. Each product owns one metal, so you can tell RustyGet's rust from the Kodi Repo's cobalt at a glance.</p>
</section>
</main>
""" + footer())


def design_system(data, contrast_rows):
    org, products = data["org"], data["products"]
    entries = [org] + products
    ratio = {(pid, th): r for pid, th, r in contrast_rows}

    def swatch(e):
        lo, hi = ratio[(e["id"], "light")]["paper"], ratio[(e["id"], "dark")]["paper"]
        return (f'<div class="swatch"><i><span style="background:{e["light"]}"></span><span style="background:{e["dark"]}"></span></i>'
                f'<b>{escape(e["name"])}</b><small>{escape(e["metal"])} · {e["light"]} · {e["dark"]}</small>'
                f'<small>{lo:.1f}:1 · {hi:.1f}:1 on paper</small></div>')

    glyphs = "".join(f'<figure data-product="{e["id"]}">{hexmark(e)}<figcaption>{escape(e["name"])}</figcaption></figure>'
                     if e["id"] != "appz4fun" else
                     f'<figure>{hexmark(e)}<figcaption>Appz4Fun</figcaption></figure>' for e in entries)
    sem = [("--paper", "#f7f4ef", "#12100e", "Page background"), ("--surface", "#ffffff", "#1b1714", "Cards and raised panels"),
           ("--sunken", "#f0eae2", "#1e1915", "Code, readouts, inset areas"), ("--ink", "#1c1916", "#f1eae2", "Body text"),
           ("--muted", "#5c534b", "#b3a79b", "Secondary text"), ("--line", "#e4dcd2", "#352e28", "Borders and rules"),
           ("--patina", "#1d6f60", "#6cc9b4", "Healthy, verified, done"), ("--steel", "#3d5a73", "#9ab8d1", "Notes and references"),
           ("--amber", "#8a5a00", "#e3b45a", "Needs attention"), ("--ember", "#b02a1f", "#f2867a", "Failure and danger")]
    semsw = "".join(f'<div class="swatch"><i><span style="background:{l}"></span><span style="background:{d}"></span></i>'
                    f'<b>{n}</b><small>{l} · {d}</small><small>{escape(u)}</small></div>' for n, l, d, u in sem)
    rows = "".join(f'<tr><td><code>{p["id"]}</code></td><td>{escape(p["name"])}</td><td>{escape(p["metal"])}</td>'
                   f'<td>{"Large" if p.get("flagship") else "Small"}</td></tr>' for p in products)
    demo = next(p for p in products if p["id"] == "rustyget")
    small = next(p for p in products if p["id"] == "zipfast")
    return (head("Oxide design system · Appz4Fun", "Oxide is the Appz4Fun design system: tokens, product metals, hex glyphs, components and README cards for every project.")
            + masthead(org, "design-system.html") + f"""<main id="main" class="wrap">
<section class="hero" style="grid-template-columns:1fr">
  <div>
    <p class="eyebrow">appz4fun :: oxide :: v1</p>
    <h1>Oxide, the design system<br><span>for every Appz4Fun project.</span></h1>
    <p class="lede">Metals and the oxides that form on them. Warm paper and cast-iron ink carry the page. Each product owns one metal as its accent, and semantic colors keep one meaning everywhere. Oxide started in RustyGet; this is the same system, grown to cover the whole org.</p>
    <div class="actions"><a class="button primary" href="#adopt">Use it in a project</a><a class="button" href="#cards">README cards</a></div>
  </div>
</section>

<section class="section prose">
  <h2>Principles</h2>
  <ul>
    <li><strong>Functional first.</strong> Every element helps a reader find, read or act. Decoration that does none of those stays out.</li>
    <li><strong>Quiet surfaces, one accent.</strong> Paper and ink carry the page. The product's metal marks the single most important action or state in view.</li>
    <li><strong>Color carries meaning.</strong> Patina means healthy, amber means attention, ember means danger, in every product. Product metals are only for identity and action.</li>
    <li><strong>Readable in both themes.</strong> Every text color passes WCAG AA (4.5:1) on every surface it appears on, in light and dark. The build fails if one doesn't.</li>
    <li><strong>Feels like the toolchain.</strong> Labels are monospace, callouts read like compiler diagnostics, and readouts look like a terminal.</li>
  </ul>
</section>

<section class="section">
  <h2>Product metals</h2>
  <p class="prose">Each swatch shows the light-theme accent on the left and the dark-theme accent on the right. Set <code>data-product</code> and <code>--accent</code> and <code>--accent-soft</code> switch to that product's metal.</p>
  <div class="swatches">{"".join(swatch(e) for e in entries)}</div>
  <div class="table-wrap"><table><thead><tr><th>data-product</th><th>Product</th><th>Metal</th><th>README card</th></tr></thead><tbody>{rows}</tbody></table></div>
</section>

<section class="section">
  <h2>Semantic colors</h2>
  <p class="prose">These are shared by every product and never change with <code>data-product</code>.</p>
  <div class="swatches">{semsw}</div>
</section>

<section class="section">
  <h2>Marks</h2>
  <p class="prose">Every product mark is the same pointy-top hexagon filled with the product's metal, with a single glyph drawn in <code>--on-accent</code>. Glyphs use 4–5.5 px rounded strokes on a 64 px grid and stay inside the middle 32 px. The org mark carries a <strong>4</strong>.</p>
  <div class="glyphs">{glyphs}</div>
  <p class="prose">Ready-made files live in <a href="https://github.com/Appz4Fun/appz4fun.github.io/tree/main/assets/glyphs"><code>assets/glyphs/</code></a>: <code>&lt;id&gt;.svg</code> for light backgrounds and favicons, and <code>&lt;id&gt;-dark.svg</code> for dark ones.</p>
</section>

<section class="section prose">
  <h2>Type</h2>
  <ul>
    <li><strong>Text:</strong> the system font stack (<code>system-ui</code>). It loads instantly and matches the reader's platform.</li>
    <li><strong>Labels and code:</strong> a monospace stack starting with <code>ui-monospace</code>. Eyebrows, tags, readouts and navigation labels use it.</li>
    <li><strong>Scale:</strong> 16 px body at 1.65 line height; page titles from 34 to 51 px with tight negative tracking; eyebrows uppercase at 12 px with wide tracking.</li>
    <li><strong>Shape:</strong> 10 px radius for panels, 6 px for controls, 14 px for README cards. Borders are 1 px <code>--line</code>; shadows only on hover and floating panels.</li>
  </ul>
</section>

<section class="section">
  <h2>Components</h2>
  <h3>Buttons</h3>
  <div class="actions" style="margin-top:0"><a class="button primary" href="#">Primary action</a><a class="button" href="#">Secondary</a></div>
  <h3>Diagnostics</h3>
  <div class="prose">
    <div class="callout"><b>note:</b><p>Written in Markdown with GitHub's alert syntax, so they read the same on GitHub.</p></div>
    <div class="callout help"><b>help:</b><p>Run with <code>--dry-run</code> first to see what changes.</p></div>
    <div class="callout warning"><b>warning:</b><p>This setting sends traffic to your news servers.</p></div>
    <div class="callout caution"><b>caution:</b><p>Deletion is permanent.</p></div>
  </div>
  <h3>Flagship card and tile</h3>
  <div class="flagships">{flagship(demo)}</div>
  <div class="grid" style="max-width:560px">{tile(small)}</div>
  <h3>Readout</h3>
  <figure class="readout prose"><figcaption>illustration · a readout</figcaption><pre><span class="v">Verified</span> par2 · nothing left to repair
<span class="w"> Missing</span> 212 articles on all servers
<span class="r">Finished</span> 1 download · 0 failovers</pre></figure>
</section>

<section id="cards" class="section">
  <h2>README cards</h2>
  <p class="prose">GitHub strips CSS from READMEs, so product badges are generated SVG cards with light and dark variants. Flagships get an 840&times;200 card and everything else a 410&times;104 card. Link them like this:</p>
<pre>&lt;a href="https://rustyget.xbmc4lyfe.com/"&gt;&lt;picture&gt;
  &lt;source media="(prefers-color-scheme: dark)"
          srcset="https://appz4fun.xbmc4lyfe.com/assets/cards/rustyget-dark.svg"&gt;
  &lt;img src="https://appz4fun.xbmc4lyfe.com/assets/cards/rustyget-light.svg"
       width="100%" alt="RustyGet: Every copy of a release, working as one download."&gt;
&lt;/picture&gt;&lt;/a&gt;</pre>
  <p class="prose">For two small cards per row, use <code>width="49%"</code> on each. Shields in a product README use the product metal as their color, for example <code>https://img.shields.io/badge/docs-site-a8400f</code>.</p>
</section>

<section id="adopt" class="section prose">
  <h2>Use it in a project</h2>
<pre>&lt;html lang="en" data-product="zipfast"&gt;
&lt;link rel="stylesheet" href="https://appz4fun.xbmc4lyfe.com/oxide/oxide.css"&gt;</pre>
  <ol>
    <li>Link <code>oxide.css</code> and set <code>data-product</code> to the id from the table above.</li>
    <li>Use <code>var(--accent)</code> for links and the primary action, and the semantic tokens for state.</li>
    <li>Use the product's hex glyph as the favicon and the brand mark in the masthead.</li>
    <li>For MkDocs Material or VitePress sites, map the theme's primary color to the product's light and dark metal.</li>
  </ol>
  <p>Adding a product: add an entry to <a href="https://github.com/Appz4Fun/appz4fun.github.io/blob/main/oxide/products.json"><code>oxide/products.json</code></a> and run <code>python3 tools/build.py</code>. That regenerates the CSS, glyphs, cards, both READMEs and these pages, and it fails if the new metal misses AA contrast.</p>
</section>
</main>
""" + footer())
