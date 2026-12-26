# AGENTS.md

This repo is the Appz4Fun org site (https://appz4fun.xbmc4lyfe.com/) and the source of **Oxide**, the design
system every Appz4Fun project uses. Its README is the org's product index.

## How it is built

- `oxide/products.json` is the single source of truth: the org entry plus every product (id, name, metal,
  light/dark accent, tagline, links, hex glyph markup, and whether it is a flagship).
- `python3 tools/build.py` generates everything else from it. Never hand-edit these generated files:
  `oxide/products.css`, `assets/cards/*`, `assets/glyphs/*`, `assets/wordmark-*.svg`, `favicon.svg`,
  `index.html`, `design-system.html`, `README.md` and `profile/README.md`.
- Hand-written files are `oxide/oxide.css` (tokens and components), `tools/build.py`, `tools/pages.py`
  and `tools/agents_section.py`.
- Python 3 standard library only, with no dependencies and no build step beyond `tools/build.py`.

## Rules

- Run `python3 tools/build.py` after any change and commit the regenerated files with it. The Cloudflare
  workflow rebuilds on push, fails if a product accent misses WCAG AA (4.5:1 on paper, surface, its soft
  tint and as button text) in either theme, and fails if the committed output is stale.
- A new product's accent must be a distinct metal hue that passes the contrast check. Its glyph must fit the
  64 px hex grid, sit inside the middle 32 px and use 4–5.5 px rounded strokes drawn with `{fg}`.
- Product accents mark identity and the primary action only. State always uses patina, steel, amber and
  ember. Don't add other colors to `oxide.css`.
- Keep `--rust` and `--rust-soft` as aliases of `--accent`: RustyGet and warmup-rs stylesheets depend on them.
- Pages must work at 390 px with no horizontal scroll, in light and dark, and with reduced motion.
- `profile/README.md` is copied by hand into the public `Appz4Fun/.github` repo (path `profile/README.md`).
  After it changes, update that copy too.

## Product repos

Each product repo's `AGENTS.md` carries a generated Oxide section between `<!-- oxide:start -->` and
`<!-- oxide:end -->`. After you change a product in `products.json`, refresh it from that repo with:

```bash
python3 /path/to/appz4fun.github.io/tools/agents_section.py <product-id> AGENTS.md
```

RustyGet and nzbget-dupe-proxy (`submit_dupes_from_nzbhydra2`) require every commit to be authored,
committed and SSH-signed as xbmc4lyfe. Follow each product repo's own commit rules.
