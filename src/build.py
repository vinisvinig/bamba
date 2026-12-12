"""Gera index.html autossuficiente (fontes e imagens em base64) a partir de src/index.src.html.
Também gera o blog (/blog/, posts, feed e sitemap) a partir de src/posts/*.md via blog.py."""
import base64, pathlib, re, sys
sys.path.insert(0, str(pathlib.Path(__file__).resolve().parent))
from blog import build_blog
root = pathlib.Path(__file__).resolve().parent
html = (root / "index.src.html").read_text(encoding="utf-8")
blog_html, blog_css = build_blog()
html = html.replace("<!--BLOG-->", blog_html).replace("/*BLOG_CSS*/", blog_css)
mime = {".woff2": "font/woff2", ".webp": "image/webp"}
def uri(name):
    p = root / "assets" / name
    return f"data:{mime[p.suffix]};base64," + base64.b64encode(p.read_bytes()).decode()
assets = {"clash": "ClashDisplay-Variable.woff2", "figtree": "figtree.woff2"}
for k in ["lume", "clareira", "folego", "zenite", "lemos", "brasa", "navalha", "duna", "polpa", "palito", "nature", "iris", "varanda", "fornada", "amparo", "solelua", "vans", "havaianas", "vinicius"]:
    assets[k] = k + ".webp"
arrow = '<svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2.6" stroke-linecap="round"><path d="M5 12h14M13 6l6 6-6 6"/></svg>'
html = html.replace("{{arrow}}", arrow)
wa = '<svg viewBox="0 0 24 24" fill="currentColor" aria-hidden="true"><path d="M12 2a10 10 0 0 0-8.6 15.1L2 22l5-1.3A10 10 0 1 0 12 2Zm0 18.2a8.2 8.2 0 0 1-4.2-1.2l-.3-.2-3 .8.8-2.9-.2-.3A8.2 8.2 0 1 1 12 20.2Zm4.5-6.1c-.2-.1-1.5-.7-1.7-.8-.2-.1-.4-.1-.6.1l-.8 1c-.1.2-.3.2-.5.1a6.7 6.7 0 0 1-3.3-2.9c-.3-.4.2-.4.7-1.3.1-.2 0-.3 0-.5l-.8-1.8c-.2-.5-.4-.4-.6-.4h-.5a1 1 0 0 0-.7.3 3 3 0 0 0-.9 2.2 5.2 5.2 0 0 0 1.1 2.7 11.8 11.8 0 0 0 4.5 4c1.7.7 2.3.8 3.2.7.5-.1 1.5-.6 1.7-1.2.2-.6.2-1.1.2-1.2-.1-.1-.2-.2-.5-.3Z"/></svg>'
html = html.replace("{{wa}}", wa)
html = re.sub(r"\{\{(\w+)\}\}", lambda m: uri(assets[m.group(1)]), html)
assert "—" not in html, "travessão no texto"
(root.parent / "index.html").write_text(html, encoding="utf-8")
print("ok", len(html) // 1024, "KB")
