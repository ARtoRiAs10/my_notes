"""Frontend contract: docs page exists, names every topic, vercel config valid."""
import json
from pathlib import Path
ROOT = Path(__file__).resolve().parent.parent

def test_docs_frontend():
    html = (ROOT / "docs" / "index.html").read_text()
    data = json.loads((ROOT / "curriculum.json").read_text())
    assert len(html) > 3000
    import html as _h
    plain = _h.unescape(html)
    for t in data["topics"]:
        assert t["title"] in plain

def test_vercel_config():
    cfg = json.loads((ROOT / "vercel.json").read_text())
    assert cfg.get("outputDirectory") in ("docs", "site")  # hub repo deploys combined site/
