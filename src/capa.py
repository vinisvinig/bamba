"""Gera uma capa 1200x630 no estilo da Bombalo pra um post (quando não houver foto).
Uso: python3 src/capa.py <arquivo-saida.jpg> "<texto grande, aceita <em>>" "<texto pequeno>" [laranja|escuro|pessego|claro]
Precisa de Node com Playwright (require("playwright")). A capa vai pra src/posts/img/.
"""
import base64, json, pathlib, subprocess, sys, tempfile

root = pathlib.Path(__file__).resolve().parent
out, big, small = sys.argv[1], sys.argv[2], sys.argv[3]
tema = sys.argv[4] if len(sys.argv) > 4 else "laranja"
T = {"laranja": ("#FF5B2E", "#FFFFFF", "#141413", "#FFFFFF"), "escuro": ("#141413", "#F4F1EA", "#FF5B2E", "#FF5B2E"),
     "pessego": ("#FFD5B5", "#141413", "#FF5B2E", "#FF5B2E"), "claro": ("#F6F4EF", "#141413", "#FF5B2E", "#FF5B2E")}
bg, ink, em, ball = T[tema]
f = lambda n: base64.b64encode((root / "assets" / n).read_bytes()).decode()
html = f"""<html><head><style>
@font-face{{font-family:C;src:url(data:font/woff2;base64,{f('ClashDisplay-Variable.woff2')})}}
@font-face{{font-family:F;src:url(data:font/woff2;base64,{f('figtree.woff2')})}}
body{{margin:0;width:1200px;height:630px;background:{bg};color:{ink};font-family:F;overflow:hidden;position:relative}}
.k{{position:absolute;left:72px;top:64px;font-weight:700;font-size:30px;opacity:.85}}
.b{{position:absolute;left:68px;bottom:120px;font-family:C;font-weight:600;font-size:150px;line-height:.92;letter-spacing:-.035em;max-width:900px}}
.b em{{font-style:normal;color:{em}}}
.l{{position:absolute;left:72px;bottom:52px;font-family:C;font-weight:600;font-size:40px;letter-spacing:-.04em;display:flex;align-items:baseline}}
.l svg{{width:.54em;height:.54em;margin:0 .045em 0 .035em;overflow:visible}}
.o{{position:absolute;right:-90px;top:-70px;width:420px;height:420px;opacity:.95}}
</style></head><body>
<svg class="o" viewBox="-20 -40 140 140"><circle cx="50" cy="50" r="47" fill="{ball}" opacity=".18"/><path d="M30 68L66 32M44 32H66V54" fill="none" stroke="{ball}" stroke-opacity=".5" stroke-width="7" stroke-linecap="round" stroke-linejoin="round"/>
<g stroke="{ball}" stroke-opacity=".35" stroke-width="7" stroke-linecap="round"><path d="M39.2 -11.1L35.4 -32.7"/><path d="M71.2 -8.3L78.7 -28.9"/><path d="M97.5 10.1L114.3 -4.0"/></g></svg>
<div class="k">{small}</div><div class="b">{big}</div>
<div class="l"><span>b</span><svg viewBox="0 0 100 100"><circle cx="50" cy="50" r="47" fill="{ball if tema != 'laranja' else '#FFFFFF'}"/><path d="M30 68L66 32M44 32H66V54" fill="none" stroke="{bg}" stroke-width="11" stroke-linecap="round" stroke-linejoin="round"/></svg><span>mbalo · blog</span></div>
</body></html>"""
tmp = pathlib.Path(tempfile.mkdtemp()) / "capa.html"
tmp.write_text(html, encoding="utf-8")
js = f"""const {{chromium}}=require('playwright');(async()=>{{const b=await chromium.launch();const p=await b.newPage({{viewport:{{width:1200,height:630}}}});
await p.goto('file://'+{json.dumps(str(tmp))});await p.waitForTimeout(400);await p.screenshot({{path:{json.dumps(str(pathlib.Path(out).resolve()))},type:'jpeg',quality:90}});await b.close();}})();"""
subprocess.run(["node", "-e", js], check=True)
print("ok", out)
