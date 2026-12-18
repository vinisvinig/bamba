"""Blog da Bombalo: gera /blog/, uma página por post, feed e sitemap a partir de src/posts/*.md.

Uso: rode `python3 src/build.py` (ele chama este arquivo e também atualiza a home).
Formato de cada post: ver src/posts/COMO-POSTAR.md.
"""
import datetime as dt, html, json, pathlib, re, shutil

SITE = "https://bombalo.com.br"
ROOT = pathlib.Path(__file__).resolve().parent
OUT = ROOT.parent
POSTS = ROOT / "posts"
MESES = ["janeiro", "fevereiro", "março", "abril", "maio", "junho", "julho", "agosto",
         "setembro", "outubro", "novembro", "dezembro"]
AUTHOR = {"@type": "Person", "name": "Vinícius Girardi", "jobTitle": "Fundador da Bombalo",
          "url": SITE + "/", "sameAs": ["https://linkedin.com/in/vinicius-souza-girardi"]}
STATIC_PAGES = [("/privacidade/", "2026-12-12")]  # páginas fixas pro sitemap (url, lastmod)
HOME_COUNT = 3  # quantos posts aparecem na home

try:
    from PIL import Image, ImageOps
    HAS_PIL = True
except ImportError:  # sem Pillow, a imagem é copiada como veio
    HAS_PIL = False

esc = lambda s: html.escape(s, quote=True)


def data_br(d):
    return f"{d.day} de {MESES[d.month - 1]} de {d.year}"


def data_curta(d):
    return f"{d.day:02d}/{d.month:02d}/{d.year}"


# ---------- markdown simples (sem dependência) ----------
def inline(t):
    t = esc(t).replace("&#x27;", "'")
    t = re.sub(r"`([^`]+)`", r"<code>\1</code>", t)
    t = re.sub(r"\*\*(.+?)\*\*", r"<strong>\1</strong>", t)
    t = re.sub(r"(?<![\w*])\*(?!\s)(.+?)(?<!\s)\*(?![\w*])", r"<em>\1</em>", t)

    def link(m):
        txt, url = m.group(1), m.group(2).replace("&amp;", "&")
        ext = url.startswith("http") and not url.startswith(SITE)
        extra = ' target="_blank" rel="noopener"' if ext else ""
        return f'<a href="{esc(url)}"{extra}>{txt}</a>'
    return re.sub(r"\[([^\]]+)\]\(([^)\s]+)\)", link, t)


def md(src):
    out, para, lst, quote = [], [], None, []

    def flush():
        nonlocal para, lst, quote
        if para:
            out.append("<p>" + inline(" ".join(para)) + "</p>"); para = []
        if lst:
            tag, items = lst
            out.append(f"<{tag}>" + "".join(f"<li>{inline(i)}</li>" for i in items) + f"</{tag}>"); lst = None
        if quote:
            out.append("<blockquote><p>" + inline(" ".join(quote)) + "</p></blockquote>"); quote = []

    lines = src.splitlines()
    i = 0
    while i < len(lines):
        raw = lines[i]; i += 1
        line = raw.rstrip()
        s = line.strip()
        if s.startswith("```"):  # bloco de código
            flush(); code = []
            while i < len(lines) and not lines[i].strip().startswith("```"):
                code.append(lines[i]); i += 1
            i += 1
            out.append("<pre><code>" + esc("\n".join(code)) + "</code></pre>"); continue
        if s.startswith("|") and s.endswith("|"):  # tabela
            flush(); rows = [s]
            while i < len(lines) and lines[i].strip().startswith("|"):
                rows.append(lines[i].strip()); i += 1
            cells = [[c.strip() for c in r.strip("|").split("|")] for r in rows]
            cells = [r for r in cells if not all(set(c) <= set(":- ") for c in r)]
            head, body = cells[0], cells[1:]
            out.append('<div class="tbl"><table><thead><tr>' + "".join(f"<th>{inline(c)}</th>" for c in head) + "</tr></thead><tbody>"
                       + "".join("<tr>" + "".join(f"<td>{inline(c)}</td>" for c in r) + "</tr>" for r in body) + "</tbody></table></div>")
            continue
        if not s:
            flush(); continue
        m = re.match(r"^(#{2,4})\s+(.*)$", s)
        if m:
            flush()
            lvl = len(m.group(1))
            out.append(f"<h{lvl}>{inline(m.group(2))}</h{lvl}>"); continue
        if s.startswith("<"):  # HTML cru (ex.: <figure>)
            flush(); out.append(s); continue
        m = re.match(r"^[-•*]\s+(.*)$", s)
        n = re.match(r"^\d+[.)]\s+(.*)$", s)
        if m or n:
            if para or quote:
                flush()
            tag = "ul" if m else "ol"
            if lst and lst[0] != tag:
                flush()
            if not lst:
                lst = (tag, [])
            lst[1].append((m or n).group(1)); continue
        if s.startswith(">"):
            if para or lst:
                flush()
            quote.append(s.lstrip("> ").strip()); continue
        if lst and raw.startswith(("  ", "\t")):  # continuação de item
            lst[1][-1] += " " + s; continue
        if lst or quote:
            flush()
        para.append(s)
    flush()
    return "\n".join(out)


# ---------- leitura dos posts ----------
def parse(path):
    txt = path.read_text(encoding="utf-8")
    m = re.match(r"^---\s*\n(.*?)\n---\s*\n(.*)$", txt, re.S)
    if not m:
        raise SystemExit(f"{path.name}: falta o cabeçalho entre --- e ---")
    meta = {}
    for line in m.group(1).splitlines():
        if ":" in line:
            k, v = line.split(":", 1)
            v = v.strip()
            if len(v) > 1 and v[0] == v[-1] and v[0] in "\"'":
                v = v[1:-1]
            meta[k.strip().lower()] = v
    for k in ("title", "description", "date", "image"):
        if not meta.get(k):
            raise SystemExit(f"{path.name}: falta '{k}' no cabeçalho")
    if meta.get("draft", "").lower() in ("true", "sim", "yes"):
        return None
    slug = meta.get("slug") or path.stem
    img = POSTS / "img" / meta["image"]
    if img.suffix.lower() not in (".jpg", ".jpeg", ".png", ".webp"):
        raise SystemExit(f"{path.name}: imagem precisa ser .jpg, .png ou .webp")
    if not img.exists():
        raise SystemExit(f"{path.name}: imagem não encontrada em src/posts/img/{meta['image']}")
    cats = []
    for c in [c.strip() for c in meta.get("category", "Blog").split(",") if c.strip()] or ["Blog"]:
        c = "SEO" if c.lower().startswith("seo ") else c  # subcategoria de SEO é só SEO (pedido dele)
        if c not in cats:
            cats.append(c)
    if len(cats) > 3:
        raise SystemExit(f"{path.name}: no máximo 3 categorias")
    date = dt.date.fromisoformat(meta["date"])
    upd = dt.date.fromisoformat(meta["updated"]) if meta.get("updated") else None
    if upd and upd <= date:
        upd = None
    body = m.group(2).strip()
    words = len(re.findall(r"\w+", body))
    return {"slug": slug, "title": meta["title"], "desc": meta["description"], "date": date, "upd": upd,
            "cats": cats, "cat": cats[0], "img": img, "alt": meta.get("image_alt") or meta["title"],
            "body": md(body), "min": max(1, round(words / 200)), "url": f"{SITE}/blog/{slug}/", "capa": "capa.jpg" if HAS_PIL else "capa" + img.suffix.lower()}


def load():
    posts = [p for p in (parse(f) for f in sorted(POSTS.glob("*.md")) if not f.stem.isupper() and not f.name.startswith("_")) if p]
    slugs = [p["slug"] for p in posts]
    if len(slugs) != len(set(slugs)):
        raise SystemExit("dois posts com o mesmo slug")
    posts.sort(key=lambda p: (p["upd"] or p["date"], p["date"], p["slug"]), reverse=True)  # atualizado sobe pro topo
    return posts


# ---------- pedaços de HTML ----------
LOGO = ('<span>b</span><svg class="omark" viewBox="0 0 100 100" aria-hidden="true"><circle cx="50" cy="50" r="47" fill="#FF5B2E"/>'
        '<path class="arr" d="M30 68L66 32M44 32H66V54"/><g stroke="#FF5B2E" stroke-width="10" stroke-linecap="round">'
        '<path d="M39.2 -11.1L35.4 -32.7"/><path d="M71.2 -8.3L78.7 -28.9"/><path d="M97.5 10.1L114.3 -4.0"/></g></svg><span>mbalo</span>')


def cat_slug(c):
    import unicodedata
    c = unicodedata.normalize("NFKD", c).encode("ascii", "ignore").decode().lower()
    return re.sub(r"[^a-z0-9]+", "-", c).strip("-")


def parents(c):
    """Categoria e as categorias-mãe: "SEO local" e "SEO técnico" também contam como "SEO"."""
    return [c]


def filter_slugs(p):
    seen = []
    for c in p["cats"]:
        for x in parents(c):
            if cat_slug(x) not in seen:
                seen.append(cat_slug(x))
    return seen


def filtros(posts):
    """Botões de filtro por categoria (as com mais posts primeiro)."""
    cont = {}
    for p in posts:
        for c in {x for c in p["cats"] for x in parents(c)}:
            cont[c] = cont.get(c, 0) + 1
    cats = sorted(cont, key=lambda c: (-cont[c], c))
    if len(cats) < 2:
        return ""
    btn = lambda slug, nome, n, on: (f'<button type="button" class="chip-f{" on" if on else ""}" data-f="{slug}" '
                                    f'aria-pressed="{"true" if on else "false"}">{esc(nome)} <small>{n}</small></button>')
    return ('<div class="filters" role="group" aria-label="Filtrar posts por categoria">'
            + btn("", "Todos", len(posts), True) + "".join(btn(cat_slug(c), c, cont[c], False) for c in cats) + "</div>")


FILTER_JS = """<script>
(()=>{const bs=[...document.querySelectorAll('.chip-f')],cs=[...document.querySelectorAll('.post-grid .post-card')],
inp=document.getElementById('busca'),empty=document.getElementById('noPosts'),cnt=document.getElementById('buscaN'),
mb=document.getElementById('maisPosts'),FIRST=3,MORE=6;let lim=FIRST;
const norm=t=>t.normalize('NFD').replace(/[\\u0300-\\u036f]/g,'').toLowerCase();
let f='',q='',idx=null;
cs.forEach(c=>c._t=norm(c.innerText));
async function load(){if(idx)return;try{const r=await fetch('/blog/busca.json');const d=await r.json();idx={};d.forEach(x=>idx[x.u]=norm(x.t));cs.forEach(c=>{const k=c.getAttribute('href');if(idx[k])c._t+=' '+idx[k]});}catch(e){idx={}}apply()}
function apply(){const terms=norm(q).split(/\\s+/).filter(Boolean);let n=0;
const ok=[];cs.forEach(c=>{const show=(!f||c.dataset.cat.split(' ').includes(f))&&terms.every(t=>c._t.includes(t));c.hidden=true;if(show){ok.push(c);n++}});
ok.forEach((c,i)=>{c.hidden=i>=lim});mb.parentNode.hidden=n<=lim;
empty.hidden=n>0;cnt.textContent=(q||f)?(n===1?'1 post':n+' posts'):'';
const u=new URL(location);f?u.searchParams.set('categoria',f):u.searchParams.delete('categoria');q?u.searchParams.set('q',q):u.searchParams.delete('q');history.replaceState(null,'',u)}
function set(v){f=v;lim=FIRST;bs.forEach(b=>{const on=b.dataset.f===f;b.classList.toggle('on',on);b.setAttribute('aria-pressed',on)});apply()}
bs.forEach(b=>b.addEventListener('click',()=>set(b.dataset.f)));
inp.addEventListener('focus',load,{once:true});
inp.addEventListener('input',()=>{q=inp.value.trim();lim=FIRST;apply()});
mb.addEventListener('click',()=>{lim+=MORE;apply();const v=cs.filter(c=>!c.hidden);if(v[lim-MORE])v[lim-MORE].focus({preventScroll:true})});
inp.addEventListener('keydown',e=>{if(e.key==='Escape'){inp.value='';q='';lim=FIRST;apply()}});
document.getElementById('buscaForm').addEventListener('submit',e=>e.preventDefault());
const sp=new URLSearchParams(location.search),c0=sp.get('categoria'),q0=sp.get('q');
if(q0){inp.value=q0;q=q0;load()}
if(c0&&bs.some(b=>b.dataset.f===c0))set(c0);else apply();})();
</script>"""


def dates_html(p, cls="dates"):
    s = f'<time datetime="{p["date"].isoformat()}">{data_curta(p["date"])}</time>'
    if p["upd"]:
        s += f' · Atualizado em <time datetime="{p["upd"].isoformat()}">{data_curta(p["upd"])}</time>'
    return f'<p class="{cls}">{s}</p>'


def card(p, prefix="/blog/", lazy=True):
    """Card clicável inteiro: imagem, categoria, título, resumo, datas."""
    ld = ' loading="lazy" decoding="async"' if lazy else ""
    return (f'<a class="post-card" href="{prefix}{p["slug"]}/" data-cat="{" ".join(filter_slugs(p))}">'
            f'<span class="pc-img"><img src="/blog/{p["slug"]}/{p["capa"]}" alt="{esc(p["alt"])}" width="1200" height="630"{ld}></span>'
            f'<span class="pc-body"><span class="pc-cats">' + "".join(f'<span class="pc-cat">{esc(c)}</span>' for c in p["cats"]) + '</span>'
            f'<span class="pc-title">{esc(p["title"])}</span>'
            f'<span class="pc-desc">{esc(p["desc"])}</span>'
            f'{dates_html(p, "pc-date").replace("<p ", "<span ").replace("</p>", "</span>")}</span></a>')


def home_section(posts):
    if not posts:
        return ""
    cards = "".join(card(p) for p in posts[:HOME_COUNT])
    return f'''<section class="block" id="blog">
  <div class="wrap">
    <div class="head fade">
      <div>
        <p class="kicker">Blog</p>
        <h2 class="display">Pra teu site <em class="hl">bombar</em> no Google.</h2>
      </div>
      <p>SEO, GEO, performance e o que muda nas buscas e nas IAs, explicado sem enrolação.</p>
    </div>
    <div class="post-grid fade">{cards}</div>
    <div class="blog-all fade"><a class="btn ghost" href="/blog/">Ver todos os posts{{{{arrow}}}}</a></div>
  </div>
</section>'''


CARD_CSS = """
.post-grid{display:grid;grid-template-columns:repeat(3,minmax(0,1fr));gap:18px}
.post-card{display:flex;flex-direction:column;text-decoration:none;color:var(--ink);background:var(--bg2);border-radius:var(--r);overflow:hidden;box-shadow:inset 0 0 0 1px var(--line);transition:transform .35s cubic-bezier(.2,.7,.2,1),box-shadow .35s}
.post-card:hover{transform:translateY(-6px);box-shadow:inset 0 0 0 1px var(--line),0 24px 50px var(--shadow)}
.post-card:focus-visible{outline:3px solid var(--acc);outline-offset:3px}
.pc-img{display:block;aspect-ratio:1200/630;overflow:hidden;background:var(--bg3)}
.pc-img img{width:100%;height:100%;object-fit:cover;transition:transform .6s cubic-bezier(.2,.7,.2,1)}
.post-card:hover .pc-img img{transform:scale(1.04)}
.pc-body{display:flex;flex-direction:column;gap:10px;padding:22px 24px 24px;flex:1}
.pc-cats{display:flex;flex-wrap:wrap;gap:6px}
.pc-cat{font-size:12.5px;font-weight:800;color:var(--pill-ink);background:var(--pill);padding:5px 11px;border-radius:999px}
.pc-title{font-family:"Clash",sans-serif;font-weight:600;font-size:clamp(22px,2vw,26px);line-height:1.08;letter-spacing:-.01em}
.pc-desc{color:var(--muted);font-size:15.5px;line-height:1.5}
.pc-date{margin-top:auto;padding-top:6px;font-size:13.5px;font-weight:600;color:var(--muted)}
.blog-all{display:flex;justify-content:center;margin-top:clamp(28px,4vw,44px)}
@media (max-width:980px){.post-grid{grid-template-columns:repeat(2,minmax(0,1fr))}}
@media (max-width:620px){.post-grid{grid-template-columns:minmax(0,1fr)}}
"""

PAGE_CSS = """
@font-face{font-family:"Clash";src:url(/assets/fonts/clash.woff2) format("woff2");font-weight:200 700;font-display:swap}
@font-face{font-family:"Figtree";src:url(/assets/fonts/figtree.woff2) format("woff2");font-weight:300 900;font-display:swap}
:root{color-scheme:light dark;--bg:#FFFFFF;--bg2:#F6F4EF;--bg3:#ECE8E0;--ink:#141413;--muted:#5F5B52;--line:#E4DFD5;--acc:#FF5B2E;--pill:#FF5B2E;--pill-ink:#FFFFFF;--btn:#FF5B2E;--btn-ink:#FFFFFF;--btn-h:#F04A1C;--ghost:#C9C4B8;--navbg:rgba(255,255,255,.88);--shadow:rgba(20,20,19,.14);--r:22px}
@media (prefers-color-scheme:dark){:root{--bg:#141413;--bg2:#1D1D1B;--bg3:#262624;--ink:#F4F1EA;--muted:#A7A398;--line:#34332F;--btn:#FF5B2E;--btn-ink:#FFFFFF;--btn-h:#FF7A52;--ghost:#5a5850;--navbg:rgba(20,20,19,.86);--shadow:rgba(0,0,0,.5)}}
*{box-sizing:border-box;margin:0;padding:0;min-width:0}
html{-webkit-text-size-adjust:100%}
body{background:var(--bg);color:var(--ink);font-family:"Figtree",system-ui,sans-serif;font-size:17px;line-height:1.6;-webkit-font-smoothing:antialiased;overflow-x:clip}
img{display:block;max-width:100%;height:auto}
.wrap{width:min(1200px,100% - 40px);margin:0 auto}
.btn{font-family:inherit;display:inline-flex;align-items:center;justify-content:center;gap:10px;padding:16px 26px;border-radius:999px;background:var(--btn);color:var(--btn-ink);font-weight:800;font-size:16px;text-decoration:none;border:0;transition:transform .2s,background .2s;min-height:50px}
.btn:hover{transform:translateY(-2px);background:var(--btn-h)}
.btn.ghost{background:transparent;color:var(--ink);box-shadow:inset 0 0 0 1.5px var(--ghost)}
.btn.ghost:hover{box-shadow:inset 0 0 0 1.5px var(--ink)}
.btn svg{width:20px;height:20px;flex:none}
nav{position:sticky;top:0;z-index:50;padding:14px 0;background:var(--navbg);backdrop-filter:blur(12px);-webkit-backdrop-filter:blur(12px);box-shadow:0 1px 0 var(--line)}
nav .wrap{display:flex;align-items:center;justify-content:space-between;gap:20px}
.logo{display:flex;align-items:baseline;font-family:"Clash";font-weight:600;font-size:30px;line-height:1;text-decoration:none;letter-spacing:-.04em;color:var(--ink)}
.logo .omark{width:.54em;height:.54em;margin:0 .045em 0 .035em;overflow:visible;flex:none}
.logo .omark .arr{fill:none;stroke:var(--bg);stroke-width:11;stroke-linecap:round;stroke-linejoin:round}
nav ul{display:flex;gap:28px;list-style:none;font-weight:600;font-size:15px}
nav ul a{text-decoration:none;color:var(--muted)}
nav ul a:hover,nav ul a[aria-current]{color:var(--ink)}
nav .btn{padding:10px 18px;font-size:14.5px;min-height:0}
.crumbs{font-size:14px;font-weight:600;color:var(--muted);display:flex;gap:8px;flex-wrap:wrap}
.crumbs a{color:var(--muted);text-decoration:none}
.crumbs a:hover{color:var(--acc)}
.display{font-family:"Clash",sans-serif;font-weight:600;letter-spacing:-.02em;line-height:1}
.hl{font-style:normal;color:var(--acc)}
.kicker{font-size:14px;font-weight:600;color:var(--muted);margin-bottom:14px}
footer{padding:60px 0 34px;margin-top:40px}
footer .wrap{display:flex;justify-content:space-between;align-items:center;gap:20px;flex-wrap:wrap;font-size:14px;color:var(--muted)}
footer a{color:inherit}
.wa{position:fixed;right:20px;bottom:20px;z-index:60;display:flex;align-items:center;gap:10px;padding:14px 20px 14px 16px;border-radius:999px;background:#FFFFFF;color:#141413;font-weight:800;font-size:15px;text-decoration:none;box-shadow:0 10px 30px rgba(0,0,0,.3)}
.wa svg{width:26px;height:26px;color:#25D366;flex:none}
/* lista do blog */
.blog-hero{padding:clamp(50px,8vw,100px) 0 clamp(30px,5vw,56px)}
.blog-hero h1{font-size:clamp(48px,7vw,104px);max-width:12ch;margin-top:22px}
.blog-hero p.sub{font-size:clamp(18px,1.6vw,21px);color:var(--muted);max-width:600px;margin-top:22px}
.sr{position:absolute;width:1px;height:1px;overflow:hidden;clip:rect(0 0 0 0)}
.search{position:relative;display:flex;align-items:center;max-width:620px;margin:0 0 18px}
.search svg{position:absolute;left:20px;width:22px;height:22px;fill:none;stroke:var(--muted);stroke-width:2.2;stroke-linecap:round;pointer-events:none}
.search input{width:100%;font:inherit;font-size:17px;color:var(--ink);background:var(--bg2);border:0;border-radius:999px;padding:16px 110px 16px 54px;box-shadow:inset 0 0 0 1.5px var(--line);outline:none;transition:box-shadow .2s}
.search input:focus{box-shadow:inset 0 0 0 2px var(--acc)}
.search input::placeholder{color:var(--muted)}
.search input::-webkit-search-cancel-button{-webkit-appearance:none}
#buscaN{position:absolute;right:22px;font-size:14px;font-weight:700;color:var(--muted)}
.no-posts{padding:40px 0;font-size:18px;color:var(--muted)}
.filters{display:flex;flex-wrap:wrap;gap:10px;margin:0 0 28px}
.chip-f{font:inherit;font-size:15px;font-weight:700;cursor:pointer;padding:10px 16px;border-radius:999px;border:0;background:transparent;color:var(--ink);box-shadow:inset 0 0 0 1.5px var(--ghost);transition:background .2s,color .2s,box-shadow .2s}
.chip-f small{font-size:12.5px;font-weight:700;color:var(--muted);margin-left:2px}
.chip-f:hover{box-shadow:inset 0 0 0 1.5px var(--ink)}
.chip-f.on{background:var(--pill);color:var(--pill-ink);box-shadow:none}
.chip-f.on small{color:var(--pill-ink);opacity:.85}
.chip-f:focus-visible{outline:3px solid var(--acc);outline-offset:3px}
.post-card[hidden],.blog-all[hidden]{display:none}
/* post */
.post{width:min(760px,100% - 40px);margin:0 auto;padding:clamp(36px,6vw,70px) 0 0}
.post .pc-cats{margin:26px 0 18px}.post .pc-cat{text-decoration:none}
.post h1{font-size:clamp(38px,5.6vw,66px);line-height:1.02}
.post .meta{display:flex;flex-wrap:wrap;gap:6px 14px;align-items:center;margin-top:24px;font-size:14.5px;font-weight:600;color:var(--muted)}
.post .meta img{width:36px;height:36px;border-radius:50%;object-fit:cover}
.post .meta b{color:var(--ink)}
.post .meta .sep{font-style:normal}
.post .lead{font-size:clamp(19px,1.8vw,22px);line-height:1.5;margin-top:26px;color:var(--ink)}
.cover{width:min(1040px,100% - 40px);margin:clamp(30px,5vw,50px) auto 0;border-radius:var(--r);overflow:hidden;box-shadow:inset 0 0 0 1px var(--line)}
.cover img{width:100%;aspect-ratio:1200/630;object-fit:cover}
.prose{width:min(760px,100% - 40px);margin:clamp(30px,5vw,50px) auto 0;font-size:18px;line-height:1.75}
.prose>*+*{margin-top:1.1em}
.prose h2{font-family:"Clash";font-weight:600;font-size:clamp(28px,3vw,36px);line-height:1.1;letter-spacing:-.01em;margin-top:1.9em}
.prose h3{font-size:21px;font-weight:800;line-height:1.3;margin-top:1.6em}
.prose a{color:var(--acc);font-weight:700;text-underline-offset:3px}
.prose ul,.prose ol{padding-left:1.3em}
.prose li+li{margin-top:.45em}
.prose li::marker{color:var(--acc);font-weight:800}
.prose strong{font-weight:800}
.prose code{font-size:.88em;background:var(--bg2);box-shadow:inset 0 0 0 1px var(--line);padding:2px 7px;border-radius:7px}
.prose blockquote{padding:20px 24px;border-radius:18px;background:var(--bg2);box-shadow:inset 4px 0 0 var(--acc),inset 0 0 0 1px var(--line);font-weight:600}
.prose figure img{border-radius:16px}
.prose figcaption{font-size:14px;color:var(--muted);margin-top:8px}
.prose pre{background:var(--bg2);box-shadow:inset 0 0 0 1px var(--line);border-radius:14px;padding:16px 18px;overflow-x:auto;font-size:15px;line-height:1.6}
.prose pre code{background:none;box-shadow:none;padding:0}
.prose .tbl{overflow-x:auto}
.prose table{width:100%;border-collapse:collapse;font-size:16px}
.prose th,.prose td{text-align:left;padding:10px 12px;border-bottom:1px solid var(--line);vertical-align:top}
.prose th{font-weight:800}
.author{width:min(760px,100% - 40px);margin:clamp(44px,6vw,64px) auto 0;display:flex;gap:18px;align-items:center;padding:24px;border-radius:var(--r);background:var(--bg2);box-shadow:inset 0 0 0 1px var(--line)}
.author img{width:72px;height:72px;border-radius:50%;object-fit:cover;flex:none}
.author p{font-size:15.5px;color:var(--muted);line-height:1.5}
.author b{color:var(--ink)}
.cta{width:min(1040px,100% - 40px);margin:clamp(44px,6vw,64px) auto 0;background:#FF5B2E;color:#FFFFFF;border-radius:32px;padding:clamp(28px,5vw,56px);display:flex;justify-content:space-between;align-items:center;gap:24px;flex-wrap:wrap}
.cta h2{font-size:clamp(32px,4vw,52px);max-width:16ch}
.cta p{margin-top:12px;font-size:17px;max-width:440px}
.cta .btn{background:#FFFFFF;color:#141413}
.cta .btn:hover{background:#FFF1EA}
.more-posts{width:min(1200px,100% - 40px);margin:clamp(56px,8vw,90px) auto 0}
.more-posts h2{font-size:clamp(32px,4vw,48px);margin-bottom:28px}
@media (max-width:720px){nav ul{display:none}.wa span{display:none}.wa{padding:16px}.prose{font-size:17px}.post .meta .sep{display:none}.post .meta>span{flex-basis:100%}.post .meta>span:first-of-type{flex-basis:auto}}
"""

WA = ('<svg viewBox="0 0 24 24" fill="currentColor" aria-hidden="true"><path d="M12 2a10 10 0 0 0-8.6 15.1L2 22l5-1.3A10 10 0 1 0 12 2Zm0 18.2a8.2 8.2 0 0 1-4.2-1.2l-.3-.2-3 .8.8-2.9-.2-.3A8.2 8.2 0 1 1 12 20.2Zm4.5-6.1c-.2-.1-1.5-.7-1.7-.8-.2-.1-.4-.1-.6.1l-.8 1c-.1.2-.3.2-.5.1a6.7 6.7 0 0 1-3.3-2.9c-.3-.4.2-.4.7-1.3.1-.2 0-.3 0-.5l-.8-1.8c-.2-.5-.4-.4-.6-.4h-.5a1 1 0 0 0-.7.3 3 3 0 0 0-.9 2.2 5.2 5.2 0 0 0 1.1 2.7 11.8 11.8 0 0 0 4.5 4c1.7.7 2.3.8 3.2.7.5-.1 1.5-.6 1.7-1.2.2-.6.2-1.1.2-1.2-.1-.1-.2-.2-.5-.3Z"/></svg>')
ARROW_DOWN = '<svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2.6" stroke-linecap="round"><path d="M12 5v14M6 13l6 6 6-6"/></svg>'
ARROW = '<svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2.6" stroke-linecap="round"><path d="M5 12h14M13 6l6 6-6 6"/></svg>'

GTM_HEAD = """<script>(function(w,d,s,l,i){w[l]=w[l]||[];w[l].push({'gtm.start':
new Date().getTime(),event:'gtm.js'});var f=d.getElementsByTagName(s)[0],
j=d.createElement(s),dl=l!='dataLayer'?'&l='+l:'';j.async=true;j.src=
'https://www.googletagmanager.com/gtm.js?id='+i+dl;f.parentNode.insertBefore(j,f);
})(window,document,'script','dataLayer','GTM-54Z8V472');</script>"""
GTM_BODY = ('<noscript><iframe src="https://www.googletagmanager.com/ns.html?id=GTM-54Z8V472" height="0" width="0" '
            'style="display:none;visibility:hidden" title="Google Tag Manager"></iframe></noscript>')


def page(title, desc, canonical, og_img, og_type, ld, body, blog_nav=True):
    return f'''<!DOCTYPE html>
<html lang="pt-BR">
<head>
<meta charset="utf-8">
{GTM_HEAD}
<meta name="viewport" content="width=device-width, initial-scale=1">
<title>{esc(title)}</title>
<meta name="description" content="{esc(desc)}">
<link rel="canonical" href="{canonical}">
<meta name="robots" content="index, follow, max-image-preview:large, max-snippet:-1">
<meta property="og:type" content="{og_type}">
<meta property="og:locale" content="pt_BR">
<meta property="og:site_name" content="Bombalo">
<meta property="og:url" content="{canonical}">
<meta property="og:title" content="{esc(title)}">
<meta property="og:description" content="{esc(desc)}">
<meta property="og:image" content="{og_img}">
<meta property="og:image:width" content="1200">
<meta property="og:image:height" content="630">
<meta name="twitter:card" content="summary_large_image">
<meta name="twitter:image" content="{og_img}">
<meta name="theme-color" content="#FFFFFF" media="(prefers-color-scheme: light)">
<meta name="theme-color" content="#141413" media="(prefers-color-scheme: dark)">
<link rel="icon" href="/favicon.ico?v=2" sizes="48x48">
<link rel="icon" type="image/png" sizes="192x192" href="/favicon-192.png?v=2">
<link rel="apple-touch-icon" href="/apple-touch-icon.png">
<link rel="alternate" type="application/rss+xml" title="Blog da Bombalo" href="{SITE}/blog/feed.xml">
<link rel="preload" href="/assets/fonts/clash.woff2" as="font" type="font/woff2" crossorigin>
<script type="application/ld+json">
{json.dumps(ld, ensure_ascii=False, indent=1)}
</script>
<style>{PAGE_CSS}{CARD_CSS}</style>
</head>
<body>
{GTM_BODY}
<nav>
  <div class="wrap">
    <a class="logo" href="/" aria-label="Bombalo, início">{LOGO}</a>
    <ul>
      <li><a href="/#servicos">Serviços</a></li>
      <li><a href="/#trabalhos">Trabalhos</a></li>
      <li><a href="/blog/"{' aria-current="page"' if blog_nav else ''}>Blog</a></li>
    </ul>
    <a class="btn" href="/#contato">Pedir orçamento</a>
  </div>
</nav>
{body}
<footer>
  <div class="wrap">
    <a class="logo" href="/">{LOGO}</a>
    <span>Site bom é site que bomba. · © {dt.date.today().year} Bombalo · <a href="/blog/">Blog</a> · <a href="/privacidade/">Política de privacidade</a></span>
  </div>
</footer>
<a class="wa" href="https://wa.me/5551997078984?text=Oi%2C%20Bombalo!%20Vim%20pelo%20blog." target="_blank" rel="noopener" aria-label="Chamar no WhatsApp">{WA}<span>Chamar no WhatsApp</span></a>
</body>
</html>
'''


ORG = {"@type": "Organization", "@id": SITE + "/#bombalo", "name": "Bombalo", "url": SITE + "/",
       "logo": {"@type": "ImageObject", "url": SITE + "/logo.png", "width": 512, "height": 512}}


def post_page(p, posts):
    img = p["url"] + p["capa"]
    ld = {"@context": "https://schema.org", "@graph": [
        {"@type": "BlogPosting", "@id": p["url"] + "#post", "headline": p["title"], "description": p["desc"],
         "image": {"@type": "ImageObject", "url": img, "width": 1200, "height": 630},
         "datePublished": p["date"].isoformat(), "dateModified": (p["upd"] or p["date"]).isoformat(),
         "author": AUTHOR, "publisher": ORG, "mainEntityOfPage": p["url"], "url": p["url"],
         "inLanguage": "pt-BR", "articleSection": p["cats"], "isPartOf": {"@id": SITE + "/blog/#blog"}},
        {"@type": "BreadcrumbList", "itemListElement": [
            {"@type": "ListItem", "position": 1, "name": "Início", "item": SITE + "/"},
            {"@type": "ListItem", "position": 2, "name": "Blog", "item": SITE + "/blog/"},
            {"@type": "ListItem", "position": 3, "name": p["title"], "item": p["url"]}]}]}
    upd = (f'<i class="sep">·</i><span>Atualizado em <time datetime="{p["upd"].isoformat()}">{data_br(p["upd"])}</time></span>'
           if p["upd"] else "")
    others = [o for o in posts if o["slug"] != p["slug"]][:3]
    more = (f'<section class="more-posts"><h2 class="display">Leia também</h2><div class="post-grid">'
            + "".join(card(o) for o in others) + "</div></section>") if others else ""
    body = f'''<main>
<article>
<header class="post">
  <p class="crumbs"><a href="/">Início</a><span aria-hidden="true">/</span><a href="/blog/">Blog</a></p>
  <p class="pc-cats">{"".join(f'<a class="pc-cat" href="/blog/?categoria={cat_slug(c)}">{esc(c)}</a>' for c in p["cats"])}</p>
  <h1 class="display">{esc(p["title"])}</h1>
  <p class="lead">{esc(p["desc"])}</p>
  <p class="meta"><img src="/assets/vinicius.webp" alt="" width="36" height="36"><span>Por <b>Vinícius Girardi</b></span><i class="sep">·</i><span>Publicado em <time datetime="{p["date"].isoformat()}">{data_br(p["date"])}</time></span>{upd}<i class="sep">·</i><span>{p["min"]} min de leitura</span></p>
</header>
<figure class="cover"><img src="{p["capa"]}" alt="{esc(p["alt"])}" width="1200" height="630" fetchpriority="high"></figure>
<div class="prose">
{p["body"]}
</div>
<aside class="author"><img src="/assets/vinicius.webp" alt="Vinícius Girardi" width="72" height="72" loading="lazy"><p><b>Vinícius Girardi</b> é fundador da Bombalo, agência que cria sites do zero, rápidos e feitos pra aparecer no Google. Vem do design de produto e UX, com projetos que já impactaram mais de 2,5 milhões de usuários.</p></aside>
</article>
<section class="cta">
  <div><h2 class="display">Teu site tá ajudando ou atrapalhando?</h2><p>Manda o link e eu te devolvo 3 melhorias pra ele aparecer mais e vender mais. Grátis, resposta em até 24h.</p></div>
  <a class="btn" href="/#analise">Quero minha análise grátis{ARROW}</a>
</section>
{more}
</main>'''
    return page(f'{p["title"]} · Blog da Bombalo', p["desc"], p["url"], img, "article", ld, body)


def index_page(posts):
    url = SITE + "/blog/"
    desc = "Blog da Bombalo: SEO, GEO (otimização para buscas com IA), performance e criação de sites, explicado sem enrolação pra quem tem negócio."
    ld = {"@context": "https://schema.org", "@graph": [
        {"@type": "Blog", "@id": url + "#blog", "url": url, "name": "Blog da Bombalo", "description": desc,
         "inLanguage": "pt-BR", "publisher": ORG,
         "blogPost": [{"@type": "BlogPosting", "headline": p["title"], "url": p["url"],
                       "datePublished": p["date"].isoformat(),
                       "dateModified": (p["upd"] or p["date"]).isoformat()} for p in posts]},
        {"@type": "BreadcrumbList", "itemListElement": [
            {"@type": "ListItem", "position": 1, "name": "Início", "item": SITE + "/"},
            {"@type": "ListItem", "position": 2, "name": "Blog", "item": url}]}]}
    cards = "".join(card(p, lazy=i > 2) for i, p in enumerate(posts))
    body = f'''<main>
<header class="wrap blog-hero">
  <p class="crumbs"><a href="/">Início</a><span aria-hidden="true">/</span><span>Blog</span></p>
  <h1 class="display">Blog da <em class="hl">Bombalo</em>.</h1>
  <p class="sub">SEO, GEO, performance e tudo que faz um site aparecer no Google e nas IAs. Escrito por quem faz sites, sem enrolação.</p>
</header>
<section class="wrap">
<form class="search" id="buscaForm" role="search"><label class="sr" for="busca">Buscar no blog</label>
<svg viewBox="0 0 24 24" aria-hidden="true"><circle cx="11" cy="11" r="7"/><path d="M20 20l-4-4"/></svg>
<input id="busca" type="search" placeholder="Buscar por assunto, termo ou categoria" autocomplete="off"><span id="buscaN" aria-live="polite"></span></form>
{filtros(posts)}<div class="post-grid">{cards}</div>
<div class="blog-all" hidden><button type="button" class="btn ghost" id="maisPosts">Ver mais posts{ARROW_DOWN}</button></div>
<p class="no-posts" id="noPosts" hidden>Nenhum post encontrado. Tenta outra palavra ou limpa o filtro.</p></section>
</main>
{FILTER_JS}'''
    return page("Blog da Bombalo · SEO, GEO e sites que bombam", desc, url, SITE + "/og.jpg", "website", ld, body)


def feed(posts):
    items = "".join(f'''
  <item><title>{esc(p["title"])}</title><link>{p["url"]}</link><guid>{p["url"]}</guid>
  <pubDate>{dt.datetime.combine(p["date"], dt.time(9)).strftime("%a, %d %b %Y %H:%M:%S -0300")}</pubDate>
  <description>{esc(p["desc"])}</description></item>''' for p in posts)
    return f'''<?xml version="1.0" encoding="UTF-8"?>
<rss version="2.0"><channel>
  <title>Blog da Bombalo</title><link>{SITE}/blog/</link><language>pt-BR</language>
  <description>SEO, GEO, performance e criação de sites.</description>{items}
</channel></rss>
'''


def sitemap(posts):
    today = dt.date.today().isoformat()
    last = max(((p["upd"] or p["date"]) for p in posts), default=dt.date.today()).isoformat()
    urls = [(SITE + "/", today)] + [(SITE + u, d) for u, d in STATIC_PAGES]
    if posts:
        urls.append((SITE + "/blog/", last))
        urls += [(p["url"], (p["upd"] or p["date"]).isoformat()) for p in posts]
    body = "".join(f"\n  <url>\n    <loc>{u}</loc>\n    <lastmod>{d}</lastmod>\n  </url>" for u, d in urls)
    return f'<?xml version="1.0" encoding="UTF-8"?>\n<urlset xmlns="http://www.sitemaps.org/schemas/sitemap/0.9">{body}\n</urlset>\n'


def build_blog():
    posts = load()
    # arquivos compartilhados (fontes e foto) servidos fora do HTML
    fonts = OUT / "assets" / "fonts"
    fonts.mkdir(parents=True, exist_ok=True)
    shutil.copyfile(ROOT / "assets" / "ClashDisplay-Variable.woff2", fonts / "clash.woff2")
    shutil.copyfile(ROOT / "assets" / "figtree.woff2", fonts / "figtree.woff2")
    shutil.copyfile(ROOT / "assets" / "vinicius.webp", OUT / "assets" / "vinicius.webp")
    shih = ROOT / "assets" / "shih-tzu-404.png"
    if shih.exists():
        shutil.copyfile(shih, OUT / "assets" / "shih-tzu-404.png")
    blog = OUT / "blog"
    if blog.exists():
        shutil.rmtree(blog)  # posts apagados somem do site
    blog.mkdir()
    for p in posts:
        d = blog / p["slug"]
        d.mkdir()
        if HAS_PIL:  # recorta e reduz pra 1200x630 (tamanho de capa e de prévia em rede social)
            im = ImageOps.fit(Image.open(p["img"]).convert("RGB"), (1200, 630), Image.LANCZOS)
            im.save(d / p["capa"], "JPEG", quality=84, optimize=True, progressive=True)
        else:
            shutil.copyfile(p["img"], d / p["capa"])
        (d / "index.html").write_text(post_page(p, posts), encoding="utf-8")
    (blog / "index.html").write_text(index_page(posts), encoding="utf-8")
    (blog / "feed.xml").write_text(feed(posts), encoding="utf-8")
    busca = [{"u": f"/blog/{p['slug']}/", "t": re.sub(r"\s+", " ", re.sub(r"<[^>]+>", " ", html.unescape(p["body"])))} for p in posts]
    (blog / "busca.json").write_text(json.dumps(busca, ensure_ascii=False, separators=(",", ":")), encoding="utf-8")
    (OUT / "sitemap.xml").write_text(sitemap(posts), encoding="utf-8")
    for f in blog.rglob("*.html"):
        if "—" in f.read_text(encoding="utf-8"):
            raise SystemExit(f"travessão em {f}")
    print(f"blog ok: {len(posts)} posts")
    return home_section(posts), CARD_CSS
