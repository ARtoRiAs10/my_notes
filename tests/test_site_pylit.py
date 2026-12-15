"""Pylit site contract: every repo page has explanation/code section pairs."""
import json, re
from pathlib import Path
ROOT = Path(__file__).resolve().parent.parent
SITE = ROOT / "site"
def pages():
    return {p.stem: p for p in SITE.glob("*.html")}
def test_index_and_assets():
    assert (SITE / "index.html").is_file()
    assert (SITE / "assets" / "pylit.css").is_file()
    assert (SITE / "assets" / "interactive.js").is_file()
    assert "div.section div.docs" in (SITE / "assets" / "pylit.css").read_text()
    assert "lights-off" in (SITE / "assets" / "interactive.js").read_text()
def test_every_repo_page_is_pylit():
    data = json.loads((SITE / "data.json").read_text())
    assert len(data["projects"]) >= 38
    for repo in data["projects"]:
        h = (SITE / f"{repo}.html").read_text()
        assert h.count('class="section"') >= 2, repo
        assert 'class="docs"' in h and 'class="code"' in h, repo
        assert "lineno" in h or "highlighttable" in h, repo
        assert 'class="parent"' in h, repo
        assert (SITE / "notes" / f"{repo}.html").is_file(), repo
def test_no_broken_local_links():
    for p in SITE.glob("*.html"):
        for href in re.findall(r'href="([^"#]+)(?:#[^"]*)?"', p.read_text()):
            if href.startswith(("http", "mailto:", "assets/")) or href in ("",):
                continue
            target = (p.parent / href).resolve()
            assert target.exists(), f"{p.name} -> {href}"
def test_mha_example():
    h = (SITE / "example-mha.html").read_text()
    assert "Multi-Headed Attention" in h and "scaled_dot_product_attention" in h
# keep the old curriculum validator collectable alongside this file
