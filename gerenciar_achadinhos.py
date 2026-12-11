"""Gerenciador do Achadinhos da Kellen.
Cadastra produtos (link, nome, preço, tema, imagem), guarda em produtos.json,
salva as imagens em .\\imagens e CRIA a página Achadinhos_da_Kellen.html do zero
(o layout está dentro deste arquivo, na constante MODELO).
Também gera Achadinhos_WhatsApp.html, com as fotos embutidas, para enviar por WhatsApp.
Requer: pip install pillow
Pasta: coloque este arquivo junto do logo-kellen.png (ou dentro de .\\imagens).
"""
import base64, io, json, mimetypes, os, re, unicodedata, webbrowser
from pathlib import Path
import tkinter as tk
from tkinter import ttk, filedialog, messagebox

try:
    from PIL import Image, ImageGrab, ImageTk
except ImportError:
    Image = None

PASTA = os.path.dirname(os.path.abspath(__file__))
JSON_ARQ = os.path.join(PASTA, "produtos.json")
HTML_ARQ = os.path.join(PASTA, "Achadinhos da Kellen.html")
HTML_WHATS = os.path.join(PASTA, "Achadinhos_WhatsApp.html")
IMGS = os.path.join(PASTA, "imagens")
TEMAS = {  # chave: nome (as chaves precisam existir no TEMAS do HTML)
    "novos": "Novidades", "cortadores": "Cortadores e carimbos",
    "eletros": "Batedeiras e eletros", "utensilios": "Utensílios",
    "formas": "Formas e moldes", "texteis": "Panos e aventais",
    "embalagens": "Embalagens", "organizacao": "Organização",
}
NOME_PARA_CHAVE = {v: k for k, v in TEMAS.items()}
ICONES = {"novos": "🌷", "cortadores": "🍪", "eletros": "🥣", "utensilios": "🥄",
          "formas": "🧁", "texteis": "🧺", "embalagens": "🎀", "organizacao": "🤎"}



MODELO = r"""<!DOCTYPE html>
<html lang="pt-BR">
<head>
<meta charset="UTF-8">
<meta name="viewport" content="width=device-width, initial-scale=1">
<meta name="theme-color" content="#d62e66">
<title>Achadinhos da Kellen 💗</title>
<link rel="preconnect" href="https://fonts.googleapis.com">
<link href="https://fonts.googleapis.com/css2?family=Poppins:wght@500;600;700;800&display=swap" rel="stylesheet">
<style>
:root{--framboesa:#d62e66;--morango:#ff5c7c;--blush:#ffe3ee;--rosa:#ffc2d9;--papel:#fffafb;--ameixa:#3a1830;--suave:#8d6478;--manteiga:#ffd84d;
--f:'Poppins',system-ui,-apple-system,'Segoe UI',Roboto,sans-serif}
*{box-sizing:border-box;-webkit-tap-highlight-color:transparent}
html{background:linear-gradient(160deg,var(--framboesa),var(--morango) 55%,#ff9cba);min-height:100%}
body{margin:0;font-family:var(--f);color:var(--ameixa)}
.tela{max-width:480px;min-height:100vh;margin:0 auto;background:var(--papel);position:relative}
@media(min-width:520px){.tela{margin:24px auto;min-height:calc(100vh - 48px);border-radius:36px;overflow:hidden;box-shadow:0 30px 70px rgba(58,24,48,.35)}}

/* cabeçalho */
.hero{position:relative;overflow:hidden;color:#fff;padding:28px 20px 70px;background:linear-gradient(125deg,#c21f5a,#ff5c7c 45%,#ff9cba 75%,#ffb86b);background-size:220% 220%;animation:fluxo 14s ease-in-out infinite}
@keyframes fluxo{0%,100%{background-position:0% 50%}50%{background-position:100% 50%}}
.deco{position:absolute;pointer-events:none;animation:flutua 6s ease-in-out infinite}
.deco svg{display:block;width:100%;height:100%}
@keyframes flutua{0%,100%{transform:translateY(0) rotate(var(--r,0deg))}50%{transform:translateY(-12px) rotate(calc(var(--r,0deg) + 8deg))}}
.perfil{position:relative;z-index:1;display:flex;gap:18px;align-items:center}
.foto{position:relative;flex:none;width:96px;height:96px;border-radius:50%}
.foto::before{content:"";position:absolute;inset:-6px;border-radius:50%;background:conic-gradient(var(--manteiga),#fff,var(--rosa),var(--manteiga));animation:gira 7s linear infinite}
@keyframes gira{to{transform:rotate(360deg)}}
.foto img{position:relative;width:100%;height:100%;border-radius:50%;border:4px solid #fff;background:#fff;object-fit:cover;display:block;box-shadow:0 8px 22px rgba(90,10,40,.35)}
.nums{flex:1;display:flex;flex-direction:column;gap:8px;align-items:flex-start}
.nums div{background:rgba(255,255,255,.22);backdrop-filter:blur(4px);border:1px solid rgba(255,255,255,.45);border-radius:20px;padding:5px 14px;font-size:13px;font-weight:600}
.nums b{font-weight:800;font-size:15px}
.bio{position:relative;z-index:1;padding-top:16px}
.bio h1{margin:0;font-size:25px;font-weight:800;letter-spacing:-.3px;text-shadow:0 2px 12px rgba(90,10,40,.35)}
.bio p{margin:4px 0 0;font-size:13.5px;line-height:1.5;opacity:.96}
.onda{position:absolute;left:0;right:0;bottom:-1px;height:44px;overflow:hidden;z-index:1}
.onda svg{position:absolute;left:0;bottom:0;width:200%;height:100%}
.onda .o1{fill:rgba(255,250,251,.5);animation:desliza 9s linear infinite}
.onda .o2{fill:var(--papel);animation:desliza 15s linear infinite reverse}
@keyframes desliza{to{transform:translateX(-50%)}}
@media(prefers-reduced-motion:reduce){.hero,.deco,.foto::before,.onda svg{animation:none}}

/* destaques (temas) */
.destaques{display:flex;gap:16px;overflow-x:auto;padding:6px 20px 16px;scrollbar-width:none;cursor:grab;touch-action:pan-x}
.destaques::-webkit-scrollbar{display:none}
.dt{flex:none;width:68px;background:none;border:0;padding:0;font:600 11px/1.25 var(--f);color:var(--ameixa);text-align:center;cursor:pointer}
.dt .aro{width:64px;height:64px;border-radius:50%;padding:3px;background:var(--rosa);margin:0 auto 6px;transition:background .2s}
.dt i{font-style:normal;width:100%;height:100%;border-radius:50%;background:var(--blush);display:grid;place-items:center;font-size:26px;border:2px solid #fff}
.dt.on .aro{background:linear-gradient(135deg,var(--framboesa),var(--manteiga))}
.dt.on i{background:var(--framboesa)}
.dt.on span{color:var(--framboesa);font-weight:800}
.dt:focus-visible .aro{outline:3px solid var(--ameixa);outline-offset:2px}

/* busca */
.barra{position:sticky;top:0;z-index:5;padding:8px 16px 10px;background:rgba(255,250,251,.94);backdrop-filter:blur(8px);border-top:1px solid var(--blush);border-bottom:1px solid var(--blush)}
.busca{width:100%;border:0;border-radius:14px;background:var(--blush);padding:11px 16px;font:500 14px var(--f);color:var(--ameixa);outline:none}
.busca::placeholder{color:var(--suave)}
.busca:focus{box-shadow:0 0 0 2px var(--framboesa)}

/* feed 3 colunas, sem espaço, como no Instagram */
.feed{display:grid;grid-template-columns:repeat(3,1fr);gap:2px;padding-top:2px}
.post{position:relative;aspect-ratio:1/1;display:block;overflow:hidden;color:#fff;text-decoration:none;background:var(--blush)}
.post:focus-visible{outline:3px solid var(--ameixa);outline-offset:-3px}
.post .fundo{position:absolute;inset:0;display:grid;place-items:center;font-size:40px}
.post img{position:absolute;inset:0;width:100%;height:100%;object-fit:contain;padding:8% 8% 26%;background:#fff;transition:transform .25s}
.post:hover img{transform:scale(1.05)}
.nome{position:absolute;left:0;right:0;bottom:0;padding:18px 7px 6px;font-size:10.5px;font-weight:600;line-height:1.25;background:linear-gradient(transparent,rgba(58,24,48,.88));display:-webkit-box;-webkit-line-clamp:2;-webkit-box-orient:vertical;overflow:hidden}
.preco{position:absolute;top:6px;left:6px;background:var(--manteiga);color:var(--ameixa);font-weight:800;font-size:11px;padding:3px 8px;border-radius:12px;box-shadow:0 2px 6px rgba(58,24,48,.25)}
.vazio{grid-column:1/-1;text-align:center;padding:48px 24px;color:var(--suave);font-size:14px}
@media(min-width:520px){.nome{font-size:11.5px;padding:22px 9px 8px}.post .fundo{font-size:52px}.preco{font-size:12.5px}}

footer{padding:22px 24px 30px;margin-top:2px;background:var(--framboesa);color:#fff;text-align:center;font-size:11.5px;line-height:1.7}
footer strong{display:block;font-size:15px;margin-bottom:4px}
</style>
</head>
<body>
<div class="tela">

<header>
  <div class="hero">
    <div class="deco" style="top:14px;right:22px;width:34px;height:34px;--r:12deg"><svg viewBox="0 0 24 24"><path fill="rgba(255,255,255,.55)" d="M12 21s-8-5.2-8-11a4.5 4.5 0 0 1 8-2.8A4.5 4.5 0 0 1 20 10c0 5.8-8 11-8 11z"/></svg></div><div class="deco" style="top:84px;right:78px;width:22px;height:22px;animation-delay:-2s"><svg viewBox="0 0 24 24"><path fill="#ffd84d" d="M12 2l2.6 6.4L21 9l-5 4.4L17.5 20 12 16.6 6.5 20 8 13.4 3 9l6.4-.6z"/></svg></div><div class="deco" style="top:120px;right:14px;width:46px;height:46px;--r:-10deg;animation-delay:-4s"><svg viewBox="0 0 24 24"><circle cx="12" cy="12" r="10" fill="rgba(255,230,190,.8)"/><circle cx="8" cy="9" r="1.4" fill="#c21f5a"/><circle cx="15" cy="8" r="1.2" fill="#c21f5a"/><circle cx="14" cy="15" r="1.5" fill="#c21f5a"/><circle cx="8.5" cy="15" r="1" fill="#c21f5a"/></svg></div><div class="deco" style="bottom:78px;right:90px;width:30px;height:30px;animation-delay:-1s"><svg viewBox="0 0 24 24"><g fill="rgba(255,255,255,.55)"><circle cx="12" cy="5.5" r="4"/><circle cx="18.5" cy="10" r="4"/><circle cx="16" cy="18" r="4"/><circle cx="8" cy="18" r="4"/><circle cx="5.5" cy="10" r="4"/></g><circle cx="12" cy="12" r="3.2" fill="#ffd84d"/></svg></div><div class="deco" style="bottom:96px;left:150px;width:18px;height:18px;--r:-15deg;animation-delay:-3s"><svg viewBox="0 0 24 24"><path fill="rgba(255,216,77,.75)" d="M12 21s-8-5.2-8-11a4.5 4.5 0 0 1 8-2.8A4.5 4.5 0 0 1 20 10c0 5.8-8 11-8 11z"/></svg></div><div class="deco" style="top:16px;left:150px;width:16px;height:16px;animation-delay:-5s"><svg viewBox="0 0 24 24"><path fill="rgba(255,255,255,.7)" d="M12 2l2.6 6.4L21 9l-5 4.4L17.5 20 12 16.6 6.5 20 8 13.4 3 9l6.4-.6z"/></svg></div>
    <div class="perfil">
      <div class="foto"><img id="logo" src="%%LOGO%%" alt="Kellen Cortadores"></div>
      <div class="nums">
        <div>💗 <b id="nProd">0</b> achadinhos</div>
        <div>🌷 <b id="nTemas">0</b> temas</div>
      </div>
    </div>
    <div class="bio">
      <h1>Achadinhos da Kellen</h1>
      <p>Utensílios e ideias para confeitar com carinho 💗<br>Toque na foto e veja no Mercado Livre.</p>
    </div>
    <div class="onda" aria-hidden="true"><svg class="o1" viewBox="0 0 1200 44" preserveAspectRatio="none" aria-hidden="true"><path d="M0 22Q150 0 300 22T600 22T900 22T1200 22V44H0Z"/></svg><svg class="o2" viewBox="0 0 1200 44" preserveAspectRatio="none" aria-hidden="true"><path d="M0 22Q150 0 300 22T600 22T900 22T1200 22V44H0Z"/></svg></div>
  </div>
  <nav class="destaques" id="destaques" aria-label="Filtrar por tema"></nav>
</header>

<div class="barra">
  <input class="busca" id="q" type="search" placeholder="Buscar achadinho..." aria-label="Buscar por nome" autocomplete="off">
</div>

<main class="feed" id="feed"></main>

<footer>
  <strong>Kellen Cortadores 💗</strong>
  Os links levam ao Mercado Livre. Preços e estoque podem mudar.<br>
  Esta página contém links de afiliada: posso receber uma comissão por compras elegíveis, sem custo extra para você.
</footer>

</div>

<script>
/*
  Esta página é gerada pelo gerenciar_achadinhos.py. Não edite à mão: mudanças aqui são sobrescritas.
  Os temas aparecem sozinhos, só os que têm produto.
*/
const TEMAS = %%TEMAS%%;

const PRODUTOS = %%PRODUTOS%%;

const $ = id => document.getElementById(id);
const norm = s => (s||"").normalize("NFD").replace(/[\u0300-\u036f]/g,"").toLowerCase();
const FUNDOS = ["#ffe3ee","#ffd1e3","#ffc2d9","#ffe9a8"];
let tema = "todos", arrastou = false;

function montarTemas(){
  const usados = Object.keys(TEMAS).filter(k => PRODUTOS.some(p => p.tema === k));
  $("nProd").textContent = PRODUTOS.length;
  $("nTemas").textContent = usados.length;
  const lista = [["todos","💗","Todos"], ...usados.map(k => [k, TEMAS[k].icone, TEMAS[k].nome])];
  const box = $("destaques"); box.innerHTML = "";
  lista.forEach(([k,ic,nome]) => {
    const b = document.createElement("button");
    b.className = "dt" + (k===tema ? " on" : "");
    b.innerHTML = '<div class="aro"><i>'+ic+'</i></div><span></span>';
    b.querySelector("span").textContent = nome;
    b.onclick = () => { if(arrastou) return; tema = k; montarTemas(); render(); };
    box.append(b);
  });
}

/* arrastar com o mouse no computador (no celular já é com o dedo) */
(function(){
  const box = $("destaques"); let x0, s0, down = false;
  box.addEventListener("pointerdown", e => { if(e.pointerType!=="mouse") return; down = true; arrastou = false; x0 = e.clientX; s0 = box.scrollLeft; });
  window.addEventListener("pointermove", e => { if(!down) return; const d = e.clientX - x0; if(Math.abs(d) > 5) arrastou = true; box.scrollLeft = s0 - d; });
  window.addEventListener("pointerup", () => { down = false; setTimeout(() => arrastou = false, 0); });
})();

function render(){
  const t = norm($("q").value.trim());
  const vis = PRODUTOS.filter(p => (tema==="todos" || p.tema===tema) && norm(p.nome).includes(t));
  const g = $("feed"); g.innerHTML = "";
  if(!vis.length){ g.innerHTML = '<div class="vazio">Nada por aqui. Tente outra busca ou tema 💗</div>'; return; }
  vis.forEach((p, n) => {
    const a = document.createElement("a");
    a.className = "post"; a.href = p.link; a.target = "_blank"; a.rel = "noopener noreferrer sponsored";
    a.setAttribute("aria-label", p.nome);
    const info = TEMAS[p.tema] || {nome:p.tema, icone:"🌷"};
    const fd = document.createElement("div"); fd.className = "fundo"; fd.textContent = info.icone;
    fd.style.background = FUNDOS[n % FUNDOS.length];
    a.append(fd);
    if(p.foto){ const im = new Image(); im.src = p.foto; im.alt = ""; im.loading = "lazy"; im.onerror = () => im.remove(); a.append(im); }
    if(p.preco){ const pr = document.createElement("span"); pr.className = "preco"; pr.textContent = p.preco; a.append(pr); }
    const nm = document.createElement("div"); nm.className = "nome"; nm.textContent = p.nome;
    a.append(nm); g.append(a);
  });
}

$("q").addEventListener("input", render);
montarTemas(); render();
</script>
</body>
</html>
"""


def slug(txt):
    txt = unicodedata.normalize("NFD", txt).encode("ascii", "ignore").decode()
    return re.sub(r"[^a-z0-9]+", "-", txt.lower()).strip("-")[:50] or "produto"


def _data_uri(caminho, max_lado=None):
    """Lê uma imagem e devolve data:URI (reduzida, se tiver Pillow e max_lado)."""
    if not os.path.exists(caminho):
        return None
    if Image and max_lado:
        img = Image.open(caminho)
        fundo_transp = img.mode in ("RGBA", "LA", "P")
        img = img.convert("RGBA" if fundo_transp else "RGB"); img.thumbnail((max_lado, max_lado))
        buf = io.BytesIO()
        if fundo_transp:
            img.save(buf, "PNG", optimize=True); mime = "image/png"
        else:
            img.save(buf, "JPEG", quality=80); mime = "image/jpeg"
        return "data:%s;base64,%s" % (mime, base64.b64encode(buf.getvalue()).decode())
    mime = mimetypes.guess_type(caminho)[0] or "image/jpeg"
    return "data:%s;base64,%s" % (mime, base64.b64encode(open(caminho, "rb").read()).decode())


def logo_src():
    for c in (os.path.join(PASTA, "logo-kellen.png"), os.path.join(IMGS, "logo-kellen.png")):
        uri = _data_uri(c, 192)
        if uri:
            return uri
    return "logo-kellen.png"  # sem logo na pasta: a página só não mostra a imagem


def gerar_html(prods, embutir_fotos=False, destino=None):
    """Cria a página inteira a partir do MODELO. Com embutir_fotos=True as fotos vão dentro do HTML."""
    lista = []
    for p in prods:
        q = dict(p)
        if embutir_fotos and q.get("foto"):
            q["foto"] = _data_uri(os.path.join(PASTA, q["foto"]), 520) or q["foto"]
        lista.append(q)
    temas = {k: {"nome": n, "icone": ICONES.get(k, "🌷")} for k, n in TEMAS.items()}
    txt = (MODELO
           .replace("%%LOGO%%", logo_src())
           .replace("%%TEMAS%%", json.dumps(temas, ensure_ascii=False, indent=2))
           .replace("%%PRODUTOS%%", json.dumps(lista, ensure_ascii=False, indent=2)))
    destino = destino or HTML_ARQ
    with open(destino, "w", encoding="utf-8") as f:
        f.write(txt)
    return destino


class App(tk.Tk):
    def __init__(self):
        super().__init__()
        self.title("Achadinhos da Kellen")
        self.geometry("860x540")
        self.prods = json.load(open(JSON_ARQ, encoding="utf-8")) if os.path.exists(JSON_ARQ) else []
        self.idx = None       # produto selecionado (None = novo)
        self.img_nova = None  # imagem (PIL) ainda não salva
        self.foto = ""        # caminho relativo da foto já salva
        self.thumb = None

        esq = ttk.Frame(self); esq.pack(side="left", fill="y", padx=8, pady=8)
        self.lb = tk.Listbox(esq, width=34, exportselection=False)
        self.lb.pack(fill="both", expand=True)
        self.lb.bind("<<ListboxSelect>>", self.escolher)
        bt = ttk.Frame(esq); bt.pack(fill="x", pady=4)
        for t, c in (("Novo", self.novo), ("Excluir", self.excluir), ("▲", lambda: self.mover(-1)), ("▼", lambda: self.mover(1))):
            ttk.Button(bt, text=t, width=7, command=c).pack(side="left", padx=1)
        ttk.Button(esq, text="Abrir página no navegador", command=lambda: webbrowser.open(Path(HTML_ARQ).as_uri())).pack(fill="x")
        ttk.Button(esq, text="Gerar versão para WhatsApp (fotos embutidas)", command=self.whats).pack(fill="x", pady=(4, 0))

        dir_ = ttk.Frame(self); dir_.pack(side="left", fill="both", expand=True, padx=8, pady=8)
        self.v_link, self.v_nome, self.v_preco, self.v_tema = (tk.StringVar() for _ in range(4))
        for r, (rot, var) in enumerate((("Link:", self.v_link), ("Nome:", self.v_nome), ("Preço:", self.v_preco))):
            ttk.Label(dir_, text=rot).grid(row=r, column=0, sticky="e", pady=4)
            ttk.Entry(dir_, textvariable=var, width=60).grid(row=r, column=1, sticky="we", pady=4)
        ttk.Label(dir_, text="Tema:").grid(row=3, column=0, sticky="e", pady=4)
        ttk.Combobox(dir_, textvariable=self.v_tema, values=list(TEMAS.values()), state="readonly", width=30).grid(row=3, column=1, sticky="w")
        ttk.Label(dir_, text="Imagem:").grid(row=4, column=0, sticky="ne", pady=6)
        im = ttk.Frame(dir_); im.grid(row=4, column=1, sticky="w")
        ttk.Button(im, text="Colar print (Win+Shift+S)", command=self.colar).pack(side="left")
        ttk.Button(im, text="Escolher arquivo...", command=self.arquivo).pack(side="left", padx=6)
        self.lbl_img = ttk.Label(dir_, text="(sem imagem)")
        self.lbl_img.grid(row=5, column=1, sticky="w", pady=6)
        ttk.Button(dir_, text="💾 Salvar produto e gerar página", command=self.salvar).grid(row=6, column=1, sticky="w", pady=14)
        dir_.columnconfigure(1, weight=1)
        self.atualizar_lista(); self.novo()
        if not os.path.exists(HTML_ARQ):
            gerar_html(self.prods)  # cria a página já na primeira abertura

    def atualizar_lista(self, sel=None):
        self.lb.delete(0, "end")
        for p in self.prods:
            self.lb.insert("end", ("🖼 " if p.get("foto") else "▫ ") + p["nome"])
        if sel is not None:
            self.lb.selection_set(sel)

    def preencher(self, p):
        self.v_link.set(p.get("link", "")); self.v_nome.set(p.get("nome", "")); self.v_preco.set(p.get("preco", ""))
        self.v_tema.set(TEMAS.get(p.get("tema", "novos"), "Novidades"))
        self.foto = p.get("foto", ""); self.img_nova = None
        self.mostrar_img()

    def mostrar_img(self):
        img = self.img_nova
        if img is None and self.foto and Image:
            cam = os.path.join(PASTA, self.foto)
            img = Image.open(cam) if os.path.exists(cam) else None
        if img is not None and Image:
            t = img.copy(); t.thumbnail((140, 140))
            self.thumb = ImageTk.PhotoImage(t)
            self.lbl_img.config(image=self.thumb, text="", compound="top")
        else:
            self.thumb = None
            self.lbl_img.config(image="", text="(sem imagem)")

    def novo(self):
        self.idx = None; self.lb.selection_clear(0, "end")
        self.preencher({"tema": "novos"})

    def escolher(self, _=None):
        s = self.lb.curselection()
        if s:
            self.idx = s[0]; self.preencher(self.prods[self.idx])

    def colar(self):
        if not Image:
            return messagebox.showerror("Falta o Pillow", "Instale com:  pip install pillow")
        img = ImageGrab.grabclipboard()
        if isinstance(img, list):  # arquivo copiado no Explorer
            img = Image.open(img[0]) if img else None
        if img is None:
            return messagebox.showinfo("Sem imagem", "Nenhuma imagem na área de transferência.\nUse Win+Shift+S, selecione a foto do produto e tente de novo.")
        self.img_nova = img.convert("RGB"); self.mostrar_img()

    def arquivo(self):
        if not Image:
            return messagebox.showerror("Falta o Pillow", "Instale com:  pip install pillow")
        c = filedialog.askopenfilename(filetypes=[("Imagens", "*.png *.jpg *.jpeg *.webp")])
        if c:
            self.img_nova = Image.open(c).convert("RGB"); self.mostrar_img()

    def salvar(self):
        nome, link = self.v_nome.get().strip(), self.v_link.get().strip()
        if not nome or not link:
            return messagebox.showwarning("Faltou algo", "Preencha pelo menos o nome e o link.")
        foto = self.foto
        if self.img_nova is not None:
            os.makedirs(IMGS, exist_ok=True)
            img = self.img_nova; img.thumbnail((700, 700))
            foto = "imagens/" + slug(nome) + ".jpg"
            img.save(os.path.join(PASTA, foto), quality=85)
        p = {"nome": nome, "tema": NOME_PARA_CHAVE.get(self.v_tema.get(), "novos"),
             "foto": foto, "preco": self.v_preco.get().strip(), "link": link}
        if self.idx is None:
            self.prods.append(p); self.idx = len(self.prods) - 1
        else:
            self.prods[self.idx] = p
        self.gravar(); self.foto = foto; self.img_nova = None

    def whats(self):
        try:
            d = gerar_html(self.prods, embutir_fotos=True, destino=HTML_WHATS)
        except Exception as e:
            return messagebox.showerror("Erro", str(e))
        messagebox.showinfo("Pronto", "Arquivo único criado (fotos dentro do HTML):\n" + d)

    def gravar(self):
        json.dump(self.prods, open(JSON_ARQ, "w", encoding="utf-8"), ensure_ascii=False, indent=2)
        gerar_html(self.prods)
        self.atualizar_lista(self.idx)

    def excluir(self):
        if self.idx is not None and messagebox.askyesno("Excluir", "Excluir este produto?"):
            del self.prods[self.idx]; self.idx = None
            self.gravar(); self.novo()

    def mover(self, d):
        i = self.idx
        if i is not None and 0 <= i + d < len(self.prods):
            self.prods[i], self.prods[i + d] = self.prods[i + d], self.prods[i]
            self.idx = i + d; self.gravar()


if __name__ == "__main__":
    App().mainloop()
