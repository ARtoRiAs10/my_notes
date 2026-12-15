#!/usr/bin/env python3
"""Build the my_notes pylit site: explanation (left) / code (right) per lesson.

Design reverse-engineered from https://nn.labml.ai/transformers/mha.html
(see LABML_ANALYSIS.md). Fresh implementation; stdlib only, Pygments used
when available for syntax highlighting.

Usage:
  python3 scripts/build_site.py [--targets DIR]   # default: ../ (siblings)
Sources:   <targets>/<repo>/curriculum.json + lessons/NN-*/{README.md, code.*}
Output: site/index.html, site/<repo>.html (38), site/notes/<repo>.html
(redirect stubs), site/example-mha.html, site/assets/{pylit.css,interactive.js}
"""
import argparse, html, json, re, sys
from pathlib import Path

HERE = Path(__file__).resolve()
ROOT = HERE.parent.parent
OWNER = "ARtoRiAs10"
MAX_CODE_LINES = 150

# ---------------- tiny markdown subset ----------------
def inline(md):
    md = html.escape(md)
    md = re.sub(r"`([^`]+)`", r"<code>\1</code>", md)
    md = re.sub(r"\*\*([^*]+)\*\*", r"<strong>\1</strong>", md)
    md = re.sub(r"\*([^*]+)\*", r"<em>\1</em>", md)
    md = re.sub(r"\[([^\]]+)\]\((https?://[^)]+)\)", r'<a href="\2">\1</a>', md)
    md = re.sub(r"\[([^\]]+)\]\(([^)]+)\)", r"\1", md)  # local links -> text
    return md

def md_to_html(md):
    out, para, lst, in_code, code_buf, code_lang = [], [], None, False, [], ""
    def flush_para():
        if para: out.append("<p>" + inline(" ".join(para)) + "</p>"); para.clear()
    def flush_list():
        nonlocal lst
        if lst: out.append("<ul>" + "".join(f"<li>{inline(x)}</li>" for x in lst) + "</ul>"); lst = None
    lines = md.splitlines()
    i = 0
    while i < len(lines):
        line = lines[i]
        if line.strip().startswith("```"):
            if in_code:
                out.append("<pre><code>" + html.escape("\n".join(code_buf)) + "</code></pre>")
                code_buf, in_code = [], False
            else:
                flush_para(); flush_list(); in_code = True
            i += 1; continue
        if in_code:
            code_buf.append(line); i += 1; continue
        m = re.match(r"^(#{1,6})\s+(.*)$", line)
        if m:
            flush_para(); flush_list()
            lvl = min(len(m.group(1)) + 1, 6)
            out.append(f"<h{lvl}>{inline(m.group(2))}</h{lvl}>"); i += 1; continue
        if re.match(r"^\s*[-*]\s+", line):
            flush_para(); lst = (lst or []) + [re.sub(r"^\s*[-*]\s+", "", line)]; i += 1; continue
        if re.match(r"^\s*\d+[.)]\s+", line):
            flush_para(); lst = (lst or []) + [re.sub(r"^\s*\d+[.)]\s+", "", line)]; i += 1; continue
        if re.match(r"^\s*\|.*\|\s*$", line) and i + 1 < len(lines) and re.match(r"^\s*\|[\s:|-]+\|\s*$", lines[i+1]):
            flush_para(); flush_list()
            head = [c.strip() for c in line.strip().strip("|").split("|")]
            i += 2; rows = []
            while i < len(lines) and re.match(r"^\s*\|.*\|\s*$", lines[i]):
                rows.append([c.strip() for c in lines[i].strip().strip("|").split("|")]); i += 1
            t = "<table><tr>" + "".join(f"<th>{inline(c)}</th>" for c in head) + "</tr>"
            for r in rows: t += "<tr>" + "".join(f"<td>{inline(c)}</td>" for c in r) + "</tr>"
            out.append(t + "</table>"); continue
        if not line.strip():
            flush_para(); flush_list(); i += 1; continue
        para.append(line.strip()); i += 1
    flush_para(); flush_list()
    if in_code: out.append("<pre><code>" + html.escape("\n".join(code_buf)) + "</code></pre>")
    return "\n".join(out)

def split_sections(md):
    """Return (title, {section_number: body}) for '## N. ...' headed lessons."""
    title = ""
    m = re.search(r"^#\s+(.*)$", md, re.M)
    if m: title = m.group(1).strip()
    secs, cur, buf = {}, None, []
    for line in md.splitlines():
        hm = re.match(r"^##\s+(\d+)[.)]\s*(.*)$", line)
        if hm:
            if cur is not None: secs[cur] = "\n".join(buf)
            cur, buf = int(hm.group(1)), []
            continue
        if re.match(r"^##\s+", line) and cur is not None:
            secs[cur] = "\n".join(buf); cur, buf = None, []
            continue
        if cur is not None: buf.append(line)
    if cur is not None: secs[cur] = "\n".join(buf)
    return title, secs

# ---------------- code highlighting ----------------
LANG_BY_EXT = {".py": "python", ".js": "javascript", ".ts": "typescript", ".java": "java",
               ".go": "go", ".rs": "rust", ".c": "c", ".cpp": "cpp", ".sh": "bash",
               ".kt": "kotlin", ".exs": "elixir", ".erl": "erlang", ".jl": "julia",
               ".dart": "dart", ".R": "r", ".tf": "terraform", ".yaml": "yaml", ".yml": "yaml",
               ".md": "markdown", ".json": "json", ".html": "html"}
def highlight(code, path):
    lang = LANG_BY_EXT.get(Path(path).suffix, "text")
    try:
        from pygments import highlight as pyg_highlight
        from pygments.lexers import get_lexer_by_name
        from pygments.formatters import HtmlFormatter
        fmt = HtmlFormatter(linenos="table", cssclass="highlight", noclasses=False)
        return pyg_highlight(code, get_lexer_by_name(lang, stripnl=False), fmt)
    except Exception:
        lines = code.splitlines() or [""]
        rows = "".join(f'<span class="lineno">{i}</span>{html.escape(l)}\n' for i, l in enumerate(lines, 1))
        return f'<div class="highlight"><pre>{rows}</pre></div>'

# ---------------- page shell (pylit anatomy) ----------------
def shell(title, description, crumbs, body, depth=""):
    crumb_html = "".join(f'<a class="parent" href="{depth}{href}">{html.escape(name)}</a>' for name, href in crumbs)
    return f"""<!DOCTYPE html>
<html lang="en"><head><meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1.0">
<meta name="description" content="{html.escape(description, quote=True)}">
<title>{html.escape(title)}</title>
<link rel="stylesheet" href="{depth}assets/pylit.css">
<link rel="stylesheet" href="https://cdn.jsdelivr.net/npm/katex@0.16.11/dist/katex.min.css">
<script defer src="https://cdn.jsdelivr.net/npm/katex@0.16.11/dist/katex.min.js"></script>
<script defer src="https://cdn.jsdelivr.net/npm/katex@0.16.11/dist/contrib/auto-render.min.js"
  onload="window.renderMathInElement&&renderMathInElement(document.body)"></script>
</head><body>
<button id="themeBtn" title="Toggle light/dark">◐ theme</button>
<div id="container"><div id="background"></div>
{body}
<div class="footer">
  <a href="{depth}index.html">all notes</a> ·
  <a href="https://github.com/{OWNER}/my_notes">source on GitHub</a> ·
  <a href="https://github.com/{OWNER}">@{OWNER}</a> ·
  built by <a href="https://github.com/{OWNER}/my_notes/blob/main/scripts/build_site.py">scripts/build_site.py</a>
</div></div>
<div id="modal"><span class="close">&times;</span><div><img alt=""><p></p></div></div>
<script src="{depth}assets/interactive.js"></script>
</body></html>"""

def section(anchor, docs_html, code_html):
    return (f'<div class="section" id="{anchor}"><div class="docs">'
            f'<span class="section-link"><a href="#{anchor}">#</a></span>{docs_html}</div>'
            f'<div class="code">{code_html}</div></div>')

def code_block(code_text, src_path, github_url):
    lines = code_text.splitlines()
    truncated = len(lines) > MAX_CODE_LINES
    shown = "\n".join(lines[:MAX_CODE_LINES])
    name = Path(src_path).name
    head = (f'<p class="code-head"><a href="{github_url}">{html.escape(src_path)}</a> '
            f'· {len(lines)} lines <button data-copy style="float:right">copy</button></p>')
    if truncated: head += f'<p class="code-head">… first {MAX_CODE_LINES} lines shown — full file at the link above.</p>'
    return head + highlight(shown, src_path)

# ---------------- lesson extraction ----------------
def find_code_file(lesson_dir, meta_code=""):
    cands = [p for p in sorted(lesson_dir.iterdir()) if p.is_file() and p.name not in ("README.md",)
             and not p.name.endswith((".pyc",)) and "__pycache__" not in str(p)]
    pref = [p for p in cands if p.name.startswith("code.")]
    if pref: return pref[0]
    if meta_code:
        m = [p for p in cands if p.name == meta_code]
        if m: return m[0]
    nonmd = [p for p in cands if p.suffix != ".md"]
    return (nonmd or cands or [None])[0]

def lesson_section(repo_dir, lesson_dir, gh_base, meta_topic):
    read_me = lesson_dir / "README.md"
    md = read_me.read_text(encoding="utf-8", errors="replace") if read_me.is_file() else ""
    title, secs = split_sections(md)
    title = title or meta_topic.get("title") or lesson_dir.name
    title = re.sub(r"^Lesson\s*\d+\s*[—-]\s*", "", title)
    if secs:
        docs = ""
        for n in (1, 2, 3):
            if n in secs: docs += md_to_html(secs[n])
        for n, label in ((5, "Practice assignment"), (6, "Real-world scenario"), (7, "Self-check")):
            if n in secs:
                docs += f"<details><summary>{label}</summary>{md_to_html(secs[n])}</details>"
        if not docs.strip(): docs = md_to_html(md[:6000])
    else:
        docs = md_to_html(md[:8000])
    docs = f"<h2>{html.escape(title)}</h2>" + docs
    code_file = find_code_file(lesson_dir, meta_topic.get("code", ""))
    anchor = re.sub(r"[^a-z0-9]+", "-", lesson_dir.name.lower()).strip("-")
    if code_file is not None:
        try: code_text = code_file.read_text(encoding="utf-8", errors="replace")
        except OSError: code_text = ""
        rel = code_file.relative_to(repo_dir.parent.parent) if False else None
        gh_url = f"{gh_base}/blob/main/{code_file.relative_to(repo_dir)}"
        src_rel = str(code_file.relative_to(repo_dir))
        code_html = code_block(code_text, src_rel, gh_url) if code_text.strip() else \
            '<p class="code-head">No code file in this lesson yet — see the assignment (left).</p>'
    else:
        code_html = '<p class="code-head">No code file in this lesson yet — see the assignment (left).</p>'
    return section(anchor, docs, code_html), title

CATS = [
    ("Languages & runtimes", ["erlang_", "more_practice_in_erlang", "elixir", "odin", "C-_", "c-plus_practice",
                              "Assembly_lang", "rust_basicss", "go_practice_", "java_practice", "kotlin_practice",
                              "scala", "dart_practice", "Julia-", "R-", "javaScript_Practice", "TypeScript"]),
    ("Web & frontend", ["react", "Redux_Practice", "Framer-motion_Practice", "Python-PySide6-GUI-Practice",
                         "Streamlit", "chatbot"]),
    ("Systems, infra & backend", ["Docker_practice", "Kubernetes-Practice", "terraform", "jenkins", "github",
                                   "practice-backend", "Go_system_design_practice", "java_system_design_practice"]),
    ("Data, AI & DSA", ["Big_data", "pytorch_practice", "LLM_from_Scratch", "Ros__", "python-dsa", "Java_dsa"]),
    ("Hub", ["my_notes"]),
]

def repo_title(repo, meta):
    return meta.get("title") or repo

def build_repo_page(repo, repo_dir, meta):
    gh_base = f"https://github.com/{OWNER}/{repo}"
    topics = meta.get("topics", [])
    lesson_dirs = sorted(p for p in (repo_dir / "lessons").iterdir() if p.is_dir()) if (repo_dir / "lessons").is_dir() else []
    by_folder = {t.get("folder"): t for t in topics}
    sections_html, first = [], ""
    crumbs = [("notes", "index.html"), (repo_title(repo, meta), f"{repo}.html")]
    intro_docs = (f'<p><a class="parent" href="index.html">notes</a>'
                  f'<a class="parent" href="{repo}.html">{html.escape(repo)}</a></p>'
                  f'<h1>{html.escape(repo_title(repo, meta))}</h1>'
                  f'<p><a href="{gh_base}"><img alt="GitHub stars" src="https://img.shields.io/github/stars/{OWNER}/{repo}?style=social"></a></p>'
                  f'<p>{len(lesson_dirs)} lessons · each lesson: explanation on the left, its runnable code on the right '
                  f'(click any identifier in the code to highlight all its uses).</p>'
                  f'<p><a href="{gh_base}">View the source repo</a> · '
                  f'<a href="{gh_base}/blob/main/CHEAT_SHEET.md">cheat sheet</a> · '
                  f'<a href="{gh_base}/blob/main/INTERVIEW_QUESTIONS.md">top-50 interview Q&amp;A</a></p>')
    # intro pairs with the first lesson's code via a lead section with empty code
    sections_html.append(section("top", intro_docs, '<p class="code-head">How to read this page — pylit style: prose on the left explains the code on the right, section by section.<br><br>Click any identifier in a code panel (e.g. a function or class name) to dim everything else and glow all its occurrences. Use ◐ (top-right) to switch light/dark. On narrow screens each code block stacks below its explanation.</p>'))
    for ld in lesson_dirs:
        sec_html, _t = lesson_section(repo_dir, ld, gh_base, by_folder.get(ld.name, {}))
        sections_html.append(sec_html)
    desc = f"{repo_title(repo, meta)} — {len(lesson_dirs)} lessons, explanation left / code right (pylit style)."
    return shell(repo_title(repo, meta) + " · my_notes", desc, crumbs, "".join(sections_html), depth="")

def build_index(metas, targets):
    counts = {r: len(list((targets / r / "lessons").iterdir())) if (targets / r / "lessons").is_dir() else 0 for r in metas}
    total_lessons = sum(counts.values())
    parts = [section("top",
        '<p><a class="parent" href="index.html">notes</a></p>'
        '<h1>📚 Practice Docs — annotated notes</h1>'
        '<p>Every practice repo, rendered <strong>labml-pylit style</strong>: the explanation on the '
        'left, the runnable code it describes on the right. Click an identifier in any code panel to '
        'highlight all its uses; ◐ toggles light/dark.</p>'
        f'<p><span class="badge">{len(metas)} projects</span><span class="badge">{total_lessons} lessons</span>'
        '<span class="badge">explanation ⟷ code</span></p>'
        '<input id="q" type="search" placeholder="Filter projects…" aria-label="Filter projects">',
        '<p class="code-head">Design notes: this layout is reverse-engineered from '
        '<a href="https://nn.labml.ai/transformers/mha.html">labml’s Multi-Headed Attention page</a> — '
        'see <a href="https://github.com/ARtoRiAs10/my_notes/blob/main/LABML_ANALYSIS.md">LABML_ANALYSIS.md</a>. '
        'Worked example in the same format: <a href="example-mha.html">Multi-Headed Attention, from scratch</a>.</p>')]
    for cat, repos in CATS:
        for repo in repos:
            if repo not in metas: continue
            meta = metas[repo]
            docs = (f'<h2 data-search="{html.escape((repo + " " + repo_title(repo, meta)).lower(), quote=True)}">'
                    f'<a href="{repo}.html">{html.escape(repo_title(repo, meta))}</a></h2>'
                    f'<p>{counts.get(repo, 0)} lessons · <a href="https://github.com/{OWNER}/{repo}">source repo</a> · '
                    f'<a href="notes/{repo}.html">notes view</a></p>')
            code_file = next((targets / repo / "lessons").glob("*/code.py"), None) or \
                        next((targets / repo / "lessons").glob("*/code.*"), None)
            if code_file is not None:
                gh = f"https://github.com/{OWNER}/{repo}/blob/main/{code_file.relative_to(targets / repo)}"
                code_html = code_block(code_file.read_text(encoding="utf-8", errors="replace")[:2000],
                                       str(code_file.relative_to(targets / repo)), gh)
            else:
                code_html = '<p class="code-head">Open the project page for its per-lesson code panels.</p>'
            parts.append(section(re.sub(r"[^a-z0-9]+", "-", repo.lower()), docs, code_html))
    return shell("Practice Docs · my_notes", "Annotated practice-repo notes: explanation left, code right.",
                 [("notes", "index.html")], "".join(parts), depth="")

def build_example_mha():
    code = '''"""Scaled dot-product attention + multi-head attention (original, minimal).
Run: pip install torch  ->  python3 example-mha.py"""
import math, torch
from torch import nn

def scaled_dot_product_attention(q, k, v, mask=None):
    # q,k,v: (..., seq, d_k) / (..., seq, d_v).  Scores = Q K^T / sqrt(d_k).
    d_k = q.size(-1)
    scores = q @ k.transpose(-2, -1) / math.sqrt(d_k)
    if mask is not None:
        scores = scores.masked_fill(~mask, float("-inf"))
    weights = torch.softmax(scores, dim=-1)   # rows sum to 1
    return weights @ v, weights               # (..., seq, d_v), attn map

class MultiHeadAttention(nn.Module):
    def __init__(self, d_model, heads):
        super().__init__()
        assert d_model % heads == 0
        self.heads, self.d_k = heads, d_model // heads
        self.qkv = nn.Linear(d_model, 3 * d_model)   # fused Q,K,V projection
        self.out = nn.Linear(d_model, d_model)
    def forward(self, x, mask=None):
        B, T, C = x.shape
        q, k, v = self.qkv(x).chunk(3, dim=-1)
        def split(t):  # (B,T,C) -> (B,heads,T,d_k): each head sees its slice
            return t.view(B, T, self.heads, self.d_k).transpose(1, 2)
        y, w = scaled_dot_product_attention(split(q), split(k), split(v), mask)
        y = y.transpose(1, 2).contiguous().view(B, T, -1)  # concat heads
        return self.out(y), w
'''
    docs = """<h1>Multi-Headed Attention, from scratch</h1>
<p>An original worked example in the exact format of the reference page
(<a href="https://nn.labml.ai/transformers/mha.html">labml's MHA page</a>):
prose left, code right. The idea in one line: <strong>let every token ask a
question (query), match it against every other token's key, and return a
weighted mix of their values</strong> — done in parallel by several
independent heads, each looking at a different slice of the representation.</p>
<h2>1. Scaled dot-product attention</h2>
<p>Scores are $QK^{\\top}/\\sqrt{d_k}$; the $\\sqrt{d_k}$ keeps logits at
unit variance so softmax does not saturate. Each output row is a convex
combination of value vectors, so $\\text{out}_i = \\sum_j w_{ij}\\,v_j$
with $\\sum_j w_{ij} = 1$.</p>
<h2>2. Why multiple heads?</h2>
<p>One attention map must average all relation types into a single
distribution. <em>h</em> heads run <em>h</em> smaller attentions on
slices of width $d_k = d_{model}/h$; their outputs are concatenated and
re-projected. Same parameter budget as one big head, strictly more
expressive routing. Click <code>split</code> or <code>weights</code> in the
code to see every use glow.</p>
<details><summary>Try it</summary><p><code>pip install torch</code>, save the
code panel as <code>mha.py</code>, then:
<code>MultiHeadAttention(64, 8)(torch.randn(2, 5, 64))</code> →
output shape <code>(2, 5, 64)</code>, attention weights <code>(2, 8, 5, 5)</code>.</p></details>"""
    body = (section("top", '<p><a class="parent" href="index.html">notes</a>'
                   '<a class="parent" href="example-mha.html">attention</a></p>' + docs,
                   code_block(code, "example-mha.py", "https://github.com/ARtoRiAs10/my_notes/blob/main/site/example-mha.html")))
    return shell("Multi-Headed Attention · my_notes",
                 "Scaled dot-product and multi-head attention from scratch — explanation left, code right.",
                 [("notes", "index.html"), ("attention", "example-mha.html")], body, depth="")

def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--targets", default=str(ROOT.parent), help="dir containing practice repo checkouts")
    args = ap.parse_args()
    targets = Path(args.targets)
    site = ROOT / "site"
    (site / "assets").mkdir(parents=True, exist_ok=True)
    (site / "notes").mkdir(parents=True, exist_ok=True)
    # assets are committed next to this script's output; regenerate from repo copies if present
    for name in ("pylit.css", "interactive.js"):
        src = ROOT / "assets" / name
        if src.is_file():
            (site / "assets" / name).write_text(src.read_text())
    metas = {}
    for d in sorted(targets.iterdir()):
        cj = d / "curriculum.json"
        if d.is_dir() and cj.is_file():
            try: metas[d.name] = json.loads(cj.read_text())
            except Exception: pass
    if not metas:
        print(f"no practice repos found under {targets}", file=sys.stderr); return 1
    for repo, meta in metas.items():
        (site / f"{repo}.html").write_text(build_repo_page(repo, targets / repo, meta))
        stub = shell(repo_title(repo, meta) + " · my_notes",
                     f"{repo_title(repo, meta)} notes (pylit).",
                     [("notes", "index.html")],
                     section("top", f'<h1>{html.escape(repo_title(repo, meta))}</h1>'
                             f'<p>Notes now live in the pylit layout — '
                             f'<a href="../{repo}.html">open {html.escape(repo_title(repo, meta))}</a>.</p>',
                             '<p class="code-head">Redirect stub: the canonical page is the one linked at left.</p>'),
                     depth="../")
        (site / "notes" / f"{repo}.html").write_text(stub)
    (site / "index.html").write_text(build_index(metas, targets))
    (site / "example-mha.html").write_text(build_example_mha())
    (site / "data.json").write_text(json.dumps(
        {"projects": sorted(metas), "lessons": {r: len(list((targets / r / "lessons").iterdir())) if (targets / r / "lessons").is_dir() else 0 for r in metas}}, indent=2))
    print(f"site built: index + example-mha + {len(metas)} repo pages + {len(metas)} stubs")
    return 0

if __name__ == "__main__":
    raise SystemExit(main())
