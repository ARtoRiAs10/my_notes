# Reverse-engineering `nn.labml.ai/transformers/mha.html` → this site

Analysis of the reference page (fetched live), what makes it work, and how
each trait is re-implemented **here with fresh code** (layout/anatomy only —
no copied text, code, CSS or JS from labml; their MHA page is explained in
our own words in `site/example-mha.html`).

## 1. The core idea: *pylit* — literate programming

The page is generated from a single annotated Python source file. Every
docstring/comment block becomes a prose section; every code chunk becomes
the facing code block. Reading order = source order. There is no separate
"article" and "repo" — the explanation *is* interleaved with the code it
explains. That is the design we adopt for every notes repo:

> **Left half (40%) — explanation · Right half (60%) — the code it describes**

## 2. Anatomy of one page

| Element | labml trait | Our implementation (`scripts/build_site.py`) |
|---|---|---|
| Page shell | `#container` > `#background` (absolute right panel) + repeated `.section` rows, ` repeated `.section` rows, each holding `.docs` + `.code` | Same shell: `#container`, `#background`, one `.section` per lesson (`div.docs` / `div.code`). |
| Breadcrumb | `a.parent` uppercase white links with `>` separators (`home > transformers >`), section-anchor `#` appearing on hover | Identical pattern: `notes > <repo> > lesson`, hover `#` anchors. |
| Code panel | Right panel always a distinct shade (`#282a36` on `#1d2127`), full-height via `#background`, `<pre>` wraps long lines, 12px mono | `div.code` panel `#282a36` dark / `#ebedef` light, `white-space:pre-wrap`, line numbers. |
| Line numbers | dim `span.lineno` at inline start of every line | Pygments `linenos="table"`, styled `.linenos`. |
| Syntax theme | Pygments *Dracula* (dark) / *GitHub* (light) token colours | Same token families via Pygments `Monokai`/`Default` style classes, scoped under `.highlight`. |
| Click-to-highlight | Click any identifier (`n/nn/nc/nf`) → body gets `lights-off`, every other token dims, clicked tokens glow cyan; click again resets. KaTeX symbols get the same treatment via `.coloredeq` | Fresh `assets/interactive.js`: same interaction for code identifiers **and** math via KaTeX `coloredeq`-style spans we add (`data-eq` attributes). |
| Math | KaTeX CDN, display equations, coloured variables that link code↔formula | KaTeX CDN + auto-render of `$…$`/`$$…$$` in prose; variables tinted with `data-eq` and clickable like identifiers. Graceful fallback (raw TeX text) if CDN offline. |
| Hover state | Whole section darkens on hover (`#080a16`) | Same, per-section. |
| Light scheme | `@media (prefers-color-scheme: light)` full second palette, plus `lights-off` overrides in both | Both palettes + a manual theme toggle button (`data-theme`) on top of the media query. |
| Images | Click a diagram → fullscreen modal with zoom animation and caption | Same modal pattern in `interactive.js` for any figure in prose. |
| Badges/social | GitHub star shield under breadcrumb | Star shield for `ARtoRiAs10/my_notes`. No analytics snippet (labml ships gtag; we intentionally omit it). |
| Mobile | `<768px`: docs full-width, code drops **below** its explanation, background panel hidden | Same breakpoint behaviour. |
| Footer | centred links row | Footer with repo / profile / generator links. |

## 3. Typography & tokens (measured, then re-expressed)

- Base font-size 62.5% trick (1rem = 10px), body `1.5em/1.6`, system sans
  stack (`SF Pro / Helvetica Neue / Arial`) — we use the same stack idea
  with `system-ui` first. Mono: Monaco/Consolas stack, 12px in code panel.
- Dark palette: page `#1d2127`, panel `#282a36`, border `#353745`,
  prose `#999`, links `#bbb`, code text `#f8f8f2`.
  Light palette: page `#ecf0f3`, panel `#ebedef`, border `#e2e2eb`,
  prose `#777`. We use these measured values — palettes are facts of the
  design, the CSS that applies them is ours.
- `h1/h2` tight margins (40px/15px), inline `<code>` chips with panel
  background + 1px border, `hr` separators.

## 4. What we deliberately do *not* copy

- labml's page text, their MHA implementation, their `pylit.css` /
  `interactive.js` source (re-implemented from behaviour), and their
  Google-Analytics tag. Credit: the design pattern is labml/pylit;
  the MHA worked example here is original.
- Their dark-only-first quirk where code panel has no radius/border —
  we keep a subtle border so sections stay readable when printing.

## 5. Applying it to all notes repos

`scripts/build_site.py` (stdlib + optional Pygments):

1. For every practice repo in the sibling `targets/` tree (38 repos) read
   `curriculum.json` + each `lessons/NN-*/README.md` (explanation half)
   and its runnable `code.*` file (code half).
2. One pylit page per repo: `site/<repo>.html`, one `.section` per lesson —
   left: idea (§1), subtopics (§2), detailed explanation (§3); collapsible
   `<details>` for assignment (§5) and real-world scenario (§6);
   right: the lesson's actual code file, highlighted, line-numbered,
   capped at 150 lines with a link to the source file on GitHub.
3. `site/notes/<repo>.html` kept as a redirect stub (old links keep working).
4. `site/index.html` — same pylit shell listing all 38 projects as sections.
5. `site/example-mha.html` — original worked example replicating the
   reference page's topic/teach-order (scaled dot-product → multi-head),
   in our own words/code.

Rebuild: `python3 scripts/build_site.py` (run from this repo; sibling
checkouts of the practice repos must be in `../` — see `--targets`).
Validation: `python3 -m pytest tests/test_site_pylit.py -q`.
