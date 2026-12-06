"""Build the two offline HTML entry points from the same sources."""
from pathlib import Path

root = Path(__file__).resolve().parent
template = (root / "src/template.html").read_text(encoding="utf-8")
for marker, source in [("THREE", "vendor/three.min.js"), ("GAME", "src/game.js")]:
    script = (root / source).read_text(encoding="utf-8").replace("</script", "<\\/script")
    token = f"<!--{marker}-->"
    assert template.count(token) == 1, token
    template = template.replace(token, script)
dist = root / "dist"
dist.mkdir(exist_ok=True)
for name in ("White-Siege.html", "index.html"):
    (dist / name).write_text(template, encoding="utf-8")

(root / "index.html").write_text(template, encoding="utf-8")
