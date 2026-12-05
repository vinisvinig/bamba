"""Gera index.html autossuficiente (fontes e imagens em base64) a partir de src/index.src.html."""
import base64, pathlib, re
root = pathlib.Path(__file__).resolve().parent
html = (root / "index.src.html").read_text(encoding="utf-8")
mime = {".woff2": "font/woff2", ".webp": "image/webp"}
def uri(name):
    p = root / "assets" / name
    return f"data:{mime[p.suffix]};base64," + base64.b64encode(p.read_bytes()).decode()
assets = {"clash": "ClashDisplay-Variable.woff2", "figtree": "figtree.woff2"}
for k in ["lume", "clareira", "folego", "zenite", "lemos", "brasa", "navalha", "duna", "polpa", "palito", "nature", "iris", "varanda"]:
    assets[k] = k + ".webp"
arrow = '<svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2.6" stroke-linecap="round"><path d="M5 12h14M13 6l6 6-6 6"/></svg>'
html = html.replace("{{arrow}}", arrow)
html = re.sub(r"\{\{(\w+)\}\}", lambda m: uri(assets[m.group(1)]), html)
assert "—" not in html, "travessão no texto"
(root.parent / "index.html").write_text(html, encoding="utf-8")
print("ok", len(html) // 1024, "KB")
